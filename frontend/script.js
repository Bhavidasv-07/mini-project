const fileInput = document.getElementById("fileInput");
const uploadBtn = document.getElementById("uploadBtn");
const statusNode = document.getElementById("status");
const downloads = document.getElementById("downloads");

uploadBtn.addEventListener("click", async () => {
  const file = fileInput.files[0];
  if (!file) {
    statusNode.textContent = "Please select a file first.";
    return;
  }

  statusNode.textContent = "Uploading...";
  downloads.classList.add("hidden");

  const formData = new FormData();
  formData.append("file", file);

  try {
    const uploadResponse = await fetch("/upload", { method: "POST", body: formData });
    if (!uploadResponse.ok) throw new Error("Upload failed");
    const uploadData = await uploadResponse.json();

    statusNode.textContent = "Processing...";
    const processResponse = await fetch("/process", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ job_id: uploadData.job_id }),
    });

    if (!processResponse.ok) throw new Error("Processing failed");
    const processed = await processResponse.json();

    document.getElementById("docxLink").href = processed.downloads.docx;
    document.getElementById("pdfLink").href = processed.downloads.pdf;
    document.getElementById("xlsxLink").href = processed.downloads.xlsx;

    statusNode.textContent = "Done! Files are ready for download.";
    downloads.classList.remove("hidden");
  } catch (error) {
    statusNode.textContent = `Error: ${error.message}`;
  }
});
