const video = document.getElementById("camera");
const resultBox = document.getElementById("resultBox");
const captureBtn = document.getElementById("capture");

navigator.mediaDevices.getUserMedia({ video: true })
  .then(stream => video.srcObject = stream);

captureBtn.onclick = async () => {
    const canvas = document.createElement("canvas");
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;
    canvas.getContext("2d").drawImage(video, 0, 0);

    const blob = await new Promise(resolve => canvas.toBlob(resolve, "image/jpeg"));
    const file = new File([blob], "frame.jpg");

    const form = new FormData();
    form.append("file", file);

    const res = await fetch("http://127.0.0.1:8000/analyze", {
        method: "POST",
        body: form,
    });

    const data = await res.json();

    resultBox.innerHTML = `
        <h2>Outfit Score: ${data.outfit_score}</h2>
        <p>Body Shape: ${data.body_shape}</p>
        <p>Items: ${data.items.join(", ")}</p>
        <pre>${JSON.stringify(data.proportions, null, 2)}</pre>
    `;
};
