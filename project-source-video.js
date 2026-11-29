(() => {
  const panels = [...document.querySelectorAll('[data-source-video]')];
  if (!panels.length) return;
  let api;
  function loadAPI() {
    if (window.YT?.Player) return Promise.resolve(window.YT);
    if (!api) api = new Promise(resolve => {
      const previous = window.onYouTubeIframeAPIReady;
      window.onYouTubeIframeAPIReady = () => { previous?.(); resolve(window.YT); };
      const script = document.createElement('script');
      script.src = 'https://www.youtube.com/iframe_api';
      document.head.append(script);
    });
    return api;
  }
  panels.forEach((panel, index) => {
    const play = panel.querySelector('[data-play]');
    const pause = panel.querySelector('[data-pause]');
    const status = panel.querySelector('[data-status]');
    const start = Number(panel.dataset.start), end = Number(panel.dataset.end);
    const target = panel.querySelector('[data-player]');
    target.id = `source-feature-player-${index}`;
    let player, timer;
    play.addEventListener('click', async () => {
      if (player) { player.mute(); player.seekTo(Math.max(0,start-6), true); player.playVideo(); return; }
      play.disabled = true;
      status.textContent = 'Loading feature clip…';
      try {
        const YT = await loadAPI();
        player = new YT.Player(target.id, {
          host: 'https://www.youtube-nocookie.com', videoId: panel.dataset.sourceVideo,
          playerVars: { autoplay: 0, mute: 1, controls: 0, start: Math.max(0,start-6), end: end+3, playsinline: 1, rel: 0, disablekb: 1, iv_load_policy: 3, origin: location.origin },
          events: {
            onReady(event) {
              const frame = event.target.getIframe();
              frame.tabIndex = -1;
              frame.setAttribute('title', 'Muted source-project feature clip');
              frame.referrerPolicy = 'strict-origin-when-cross-origin';
              event.target.setPlaybackQuality?.('hd1080'); event.target.mute(); event.target.seekTo(Math.max(0,start-6), true); event.target.playVideo();
              play.disabled = false;
            },
            onStateChange(event) {
              if (event.data === YT.PlayerState.PLAYING) {
                player.mute(); panel.classList.remove('is-finished','is-paused','is-playing'); pause.hidden = false;
                status.textContent = 'Preparing game-only view…';
                setTimeout(() => { if(player.getPlayerState()===YT.PlayerState.PLAYING){panel.classList.add('is-playing');status.textContent='Playing muted feature clip';} },6000);
                clearInterval(timer);
                timer = setInterval(() => {
                  if (player.getCurrentTime() >= end - .1) {
                    panel.classList.add('is-finished'); player.pauseVideo(); clearInterval(timer); status.textContent = 'Clip finished'; play.textContent = 'Replay clip';
                  }
                }, 200);
              } else if (event.data === YT.PlayerState.PAUSED) { panel.classList.add('is-paused'); status.textContent = 'Paused'; }
              else if (event.data === YT.PlayerState.ENDED) { panel.classList.add('is-finished'); clearInterval(timer); status.textContent = 'Clip finished'; play.textContent = 'Replay clip'; }
            },
            onError() { status.textContent = 'The video provider could not load this clip.'; play.disabled = false; }
          }
        });
      } catch { status.textContent = 'The video provider could not load this clip.'; play.disabled = false; }
    });
    pause.addEventListener('click', () => { player?.pauseVideo(); });
    window.addEventListener('pagehide', () => { clearInterval(timer); player?.pauseVideo(); });
  });
})();
