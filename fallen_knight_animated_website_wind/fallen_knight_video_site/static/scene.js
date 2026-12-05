(() => {
  const video = document.querySelector(".backdrop");
  const wind = document.getElementById("wind");
  const windToggle = document.getElementById("wind-toggle");
  const pause = document.getElementById("pause");

  // Browsers require a user gesture before playing audio.
  wind.volume = 0.32;
  windToggle.addEventListener("click", async () => {
    if (wind.paused) {
      try {
        await wind.play();
        windToggle.textContent = "WIND ON";
      } catch (e) {
        windToggle.textContent = "WIND OFF";
      }
    } else {
      wind.pause();
      windToggle.textContent = "WIND OFF";
    }
  });

  pause.addEventListener("click", () => {
    if (video.paused) {
      video.play();
      pause.textContent = "PAUSE";
    } else {
      video.pause();
      pause.textContent = "PLAY";
    }
  });

  document.addEventListener("visibilitychange", () => {
    if (!document.hidden && video.paused && pause.textContent === "PAUSE") {
      video.play().catch(() => {});
    }
  });
})();
