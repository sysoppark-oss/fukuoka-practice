/* 후쿠오카 아웃리치 찬양·언어 연습 — 오프라인 캐시 서비스 워커
 * 캐시 이름을 바꾸면 다음 방문 때 새 캐시로 통째로 다시 저장됩니다.
 */
const CACHE_NAME = "fukuoka-practice-20261216_v10";

const AUDIO_FILES = Array.from({ length: 39 }, (_, i) => `./audio/p${String(i + 1).padStart(2, "0")}.mp3`).concat([
  "./audio/song_hanamo.mp3",
  "./audio/song_cb.mp3"
]);

// install 단계에서 미리 저장할 것들 (음원 41개 + 화면·아이콘)
const PRECACHE_URLS = [
  "./",
  "./index.html",
  "./banner.png",
  "./manifest.webmanifest",
  "./icon-192.png",
  "./icon-512.png"
].concat(AUDIO_FILES);

self.addEventListener("install", (event) => {
  event.waitUntil(
    (async () => {
      const cache = await caches.open(CACHE_NAME);
      // 하나가 실패해도 나머지는 저장되도록 개별 처리
      await Promise.all(
        PRECACHE_URLS.map((url) =>
          cache.add(new Request(url, { cache: "reload" })).catch(() => {})
        )
      );
      await self.skipWaiting();
    })()
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    (async () => {
      const keys = await caches.keys();
      await Promise.all(
        keys.filter((key) => key !== CACHE_NAME).map((key) => caches.delete(key))
      );
      await self.clients.claim();
    })()
  );
});

self.addEventListener("fetch", (event) => {
  const request = event.request;
  if (request.method !== "GET") return;

  let url;
  try {
    url = new URL(request.url);
  } catch (e) {
    return;
  }
  if (url.origin !== self.location.origin) return;

  // 1) version.json 은 절대 캐시하지 않고 항상 네트워크로 통과
  //    (페이지의 autoUpdateCheck 가 새 버전을 바로 알아채도록)
  if (url.pathname.endsWith("/version.json") || url.pathname.endsWith("version.json")) {
    return;
  }

  // 2) 화면(HTML)은 네트워크 우선 → 최신 화면을 보여주고, 오프라인이면 캐시로
  if (request.mode === "navigate") {
    event.respondWith(
      (async () => {
        try {
          const fresh = await fetch(request);
          if (fresh && fresh.ok) {
            const cache = await caches.open(CACHE_NAME);
            cache.put("./index.html", fresh.clone());
          }
          return fresh;
        } catch (e) {
          const cache = await caches.open(CACHE_NAME);
          return (
            (await cache.match("./index.html")) ||
            (await cache.match("./")) ||
            Response.error()
          );
        }
      })()
    );
    return;
  }

  // 3) 그 밖의 정적 파일·음원은 캐시 우선 → 없으면 받아서 저장
  event.respondWith(
    (async () => {
      const cache = await caches.open(CACHE_NAME);
      const cached = await cache.match(request, { ignoreSearch: true });
      if (cached) return cached;
      try {
        const response = await fetch(request);
        if (response && response.ok && (response.type === "basic" || response.type === "default")) {
          cache.put(request, response.clone());
        }
        return response;
      } catch (e) {
        return cached || Response.error();
      }
    })()
  );
});
