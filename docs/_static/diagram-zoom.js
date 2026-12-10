// Open PlantUML diagrams at full size on click (they are scaled down to the page width).
document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll('img[src*="_images/plantuml-"]').forEach((img) => {
    if (img.closest("a")) return;
    const link = document.createElement("a");
    link.href = img.src;
    link.target = "_blank";
    link.rel = "noopener";
    link.title = "Open diagram at full size";
    img.replaceWith(link);
    link.appendChild(img);
  });
});
