// static/js/upload.js

document.addEventListener('DOMContentLoaded', function () {
    const fileInput = document.querySelector('input[type="file"]');
    const fileLabelSpan = document.querySelector('.file-upload-label span');
    const fileUploadBox = document.querySelector('.file-upload');

    // ✅ Defensive check: ensure required elements exist
    if (!fileInput || !fileLabelSpan || !fileUploadBox) {
        console.warn("⚠️ Required upload elements not found in HTML.");
        return;
    }

    // 📦 Handle file selection via click
    fileInput.addEventListener('change', function () {
        if (this.files && this.files[0]) {
            const fileName = this.files[0].name;
            const fileSize = (this.files[0].size / 1024).toFixed(2) + ' KB';
            fileLabelSpan.textContent = `${fileName} (${fileSize})`;
        }
    });

    // 🧲 Prevent default drag events
    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
        fileUploadBox.addEventListener(eventName, e => {
            e.preventDefault();
            e.stopPropagation();
        });
    });

    // 💡 Highlight on drag
    ['dragenter', 'dragover'].forEach(eventName => {
        fileUploadBox.addEventListener(eventName, () => {
            fileUploadBox.querySelector('.file-upload-label').style.backgroundColor = '#e9f5e9';
        });
    });

    // ❌ Remove highlight on leave/drop
    ['dragleave', 'drop'].forEach(eventName => {
        fileUploadBox.addEventListener(eventName, () => {
            fileUploadBox.querySelector('.file-upload-label').style.backgroundColor = '#f1f1f1';
        });
    });

    // 🚀 Handle file drop
    fileUploadBox.addEventListener('drop', e => {
        const dt = e.dataTransfer;
        const files = dt.files;

        if (files.length) {
            fileInput.files = files;  // assign dropped file to input
            const event = new Event('change', { bubbles: true });
            fileInput.dispatchEvent(event);  // trigger label update
        }
    });
});
