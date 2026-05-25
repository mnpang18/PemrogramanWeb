function showToast(message, isHappy = true) {
    const container = document.getElementById('toast-container');
    const toast = document.createElement('div');
    toast.className = 'y2k-toast';
    
    if (!isHappy) {
        toast.style.background = '#ff6b6b'; 
        toast.style.color = 'white';
    }
    
    toast.innerHTML = `<span style="font-size: 1.2rem;">${message}</span>`;
    container.appendChild(toast);
    
    setTimeout(() => { toast.remove(); }, 3500);
}

async function toggleRoutine(checkboxElement, itemName) {
    const isChecked = checkboxElement.checked;
    
    try {
        const response = await fetch('/api/routine/toggle', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ 
                item: itemName,
                is_checked: isChecked 
            })
        });
        const data = await response.json();
        if(data.status === 'success') {
            showToast(data.message, data.checked);
        }
    } catch (error) {
        console.error('Error:', error);
    }
}

function showProductImage(selectElement, previewImageId) {
    const previewBox = document.getElementById(previewImageId).parentElement;
    const imgElement = document.getElementById(previewImageId);
    
    const selectedOption = selectElement.options[selectElement.selectedIndex];
    const imageUrl = selectedOption.getAttribute('data-image');
    
    if (imageUrl) {
        imgElement.src = imageUrl;
        previewBox.style.display = 'block'; 
    } else {
        previewBox.style.display = 'none'; 
    }
}

// Fungsi Filter / Search Bar untuk Dropdown Skincare
function filterOptions(inputElement, selectId) {
    const filter = inputElement.value.toUpperCase();
    const select = document.getElementById(selectId);
    const options = select.getElementsByTagName('option');
    
    // Looping semua opsi produk (Mulai dari index 1 untuk melewati tulisan "-- Select --")
    for (let i = 1; i < options.length; i++) {
        const txtValue = options[i].textContent || options[i].innerText;
        // Kalau huruf yang diketik ada di nama produk, tampilkan. Kalau nggak, sembunyikan!
        if (txtValue.toUpperCase().indexOf(filter) > -1) {
            options[i].style.display = "";
        } else {
            options[i].style.display = "none";
        }
    }
}

// Fungsi Filter / Search Bar
function filterOptions(inputElement, selectId) {
    const filter = inputElement.value.toUpperCase();
    const select = document.getElementById(selectId);
    const options = select.getElementsByTagName('option');
    
    for (let i = 1; i < options.length; i++) {
        const txtValue = options[i].textContent || options[i].innerText;
        if (txtValue.toUpperCase().indexOf(filter) > -1) {
            options[i].style.display = "";
        } else {
            options[i].style.display = "none";
        }
    }
}

// FUNGSI BARU: Kirim data centang ke Backend & Cek Streak!
// ==========================================
// 2. FUNGSI CHECKBOX ROUTINE & AUTO-DIARY
// ==========================================
function toggleRoutine(checkboxElem, itemKey) {
    fetch('/api/routine/toggle', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ item: itemKey, is_checked: checkboxElem.checked })
    })
    .then(response => response.json())
    .then(data => {
        if(data.status === 'success' && data.streak_updated) {
            // UBAH BARIS INI: Alur diarahkan ke Streak dulu
            alert("🎉 YAAASS! " + data.message + "\nLihat api streak kamu dulu yuk! 🔥");
            window.location.href = "/streak"; 
        }
    });
}