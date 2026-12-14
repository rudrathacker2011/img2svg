const fileInput = document.getElementById("fileInput");
const convertBtn = document.getElementById("convertBtn");
const preview = document.getElementById("preview");
const status = document.getElementById("status");
const downloadLink = document.getElementById("downloadLink");

let previewUrl = null;

convertBtn.addEventListener("click", async () => {
  const file = fileInput.files[0];

  if (!file) {
    status.textContent = "Choose an image first.";
    return;
  }

  convertBtn.disabled = true;
  status.textContent = "Converting...";
  downloadLink.style.display = "none";

  const formData = new FormData();
  formData.append("file", file);

  try {
    const response = await fetch("https://img2svg-7s1c.onrender.com/convert", {
      method: "POST",
      body: formData
    });

    if (!response.ok) {
      throw new Error(await response.text());
    }

    const svgText = await response.text();
    const svgBlob = new Blob([svgText], { type: "image/svg+xml" });

    if (previewUrl) {
      URL.revokeObjectURL(previewUrl);
    }

    previewUrl = URL.createObjectURL(svgBlob);

    const image = document.createElement("img");
    image.src = previewUrl;
    image.alt = "Converted SVG preview";
    preview.replaceChildren(image);

    downloadLink.href = previewUrl;
    downloadLink.download = file.name.replace(/\.[^.]+$/, "") + ".svg";
    downloadLink.style.display = "inline";

    status.textContent =
      `Conversion complete (${(svgBlob.size / 1024).toFixed(1)} KB).`;
  } catch (error) {
    status.textContent = `Error: ${error.message}`;
  } finally {
    convertBtn.disabled = false;
  }
});