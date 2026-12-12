// Fetch each chart's figure from the API and render it with Plotly.js.
(function () {
  "use strict";

  async function render(element) {
    try {
      const response = await fetch(element.dataset.src);
      if (!response.ok) {
        throw new Error(`HTTP ${response.status}`);
      }
      const figure = await response.json();
      await Plotly.newPlot(element, figure.data, figure.layout, { responsive: true });
    } catch (error) {
      element.textContent = `Unable to load chart: ${error.message}`;
    }
  }

  document.querySelectorAll(".chart[data-src]").forEach(render);
})();
