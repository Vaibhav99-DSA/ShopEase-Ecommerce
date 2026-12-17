document.addEventListener("DOMContentLoaded", () => {
    const searchBox = document.getElementById("searchBox");
    const searchInput = document.getElementById("searchInput");
    const clearSearchBtn = document.getElementById("clearSearchBtn");
    const searchDropdown = document.getElementById("searchDropdown");
    const productGrid = document.getElementById("productGrid");
    const productCards = productGrid ? Array.from(productGrid.querySelectorAll(".product-card")) : [];
    const noResults = document.getElementById("noResults");
    const visibleCountEl = document.getElementById("visibleCount");
    const sortSelect = document.getElementById("sortSelect");
    const filterPills = document.querySelectorAll(".filter-pill");
    const categoryCards = document.querySelectorAll(".category-card");
    const resetLinks = document.querySelectorAll(".reset-filter-link, #resetAllFiltersBtn");

    const wishlistFilterBtn = document.getElementById("wishlistFilterBtn");
    const wishlistCountEl = document.getElementById("wishlistCount");
    const toastContainer = document.getElementById("toastContainer");

    let selectedCategory = "";
    let wishlistOnly = false;
    let wishlistIds = new Set(JSON.parse(localStorage.getItem("shopease_wishlist") || "[]"));

    function showToast(message) {
        if (!toastContainer) return;
        const toast = document.createElement("div");
        toast.className = "toast-item";
        toast.textContent = message;
        toastContainer.appendChild(toast);
        setTimeout(() => toast.remove(), 2800);
    }

    function syncWishlistUI() {
        if (wishlistCountEl) {
            wishlistCountEl.textContent = wishlistIds.size;
        }
        document.querySelectorAll(".wishlist-btn").forEach(btn => {
            const id = btn.dataset.wishlistId;
            btn.classList.toggle("saved", wishlistIds.has(id));
        });
        if (wishlistFilterBtn) {
            wishlistFilterBtn.classList.toggle("active", wishlistOnly);
        }
    }

    function applyFiltersAndSort() {
        if (!productGrid) return;

        const query = searchInput ? searchInput.value.trim().toLowerCase() : "";
        if (clearSearchBtn) {
            clearSearchBtn.hidden = query.length === 0;
        }

        const sortMode = sortSelect ? sortSelect.value : "featured";
        const sortedCards = [...productCards].sort((a, b) => {
            const priceA = parseFloat(a.dataset.price || "0");
            const priceB = parseFloat(b.dataset.price || "0");
            const nameA = a.dataset.name || "";
            const nameB = b.dataset.name || "";

            if (sortMode === "price-asc") return priceA - priceB;
            if (sortMode === "price-desc") return priceB - priceA;
            if (sortMode === "name-asc") return nameA.localeCompare(nameB);
            return 0;
        });

        let visibleCount = 0;
        sortedCards.forEach(card => {
            productGrid.appendChild(card);
            const name = card.dataset.name || "";
            const category = card.dataset.category || "";
            const categoryLabel = (card.dataset.categoryLabel || "").toLowerCase();
            const desc = (card.dataset.description || "").toLowerCase();
            const id = card.dataset.id || "";

            const matchesSearch =
                !query ||
                name.includes(query) ||
                category.includes(query) ||
                categoryLabel.includes(query) ||
                desc.includes(query);
            const matchesCategory = !selectedCategory || category === selectedCategory;
            const matchesWishlist = !wishlistOnly || wishlistIds.has(id);

            const isVisible = matchesSearch && matchesCategory && matchesWishlist;
            card.style.display = isVisible ? "" : "none";
            if (isVisible) visibleCount++;
        });

        if (visibleCountEl) {
            visibleCountEl.textContent = `${visibleCount} ${visibleCount === 1 ? "item" : "items"}`;
        }
        if (noResults) {
            noResults.hidden = visibleCount !== 0;
        }

        filterPills.forEach(pill => {
            pill.classList.toggle("active", pill.dataset.category === selectedCategory);
        });
        categoryCards.forEach(card => {
            card.classList.toggle("active", card.dataset.category === selectedCategory);
        });
    }

    function renderSearchDropdown() {
        if (!searchDropdown || !searchInput) return;
        const query = searchInput.value.trim().toLowerCase();

        if (!query) {
            searchDropdown.hidden = true;
            searchDropdown.innerHTML = "";
            return;
        }

        const matches = productCards.filter(card => {
            const name = card.dataset.name || "";
            const categoryLabel = (card.dataset.categoryLabel || "").toLowerCase();
            const desc = (card.dataset.description || "").toLowerCase();
            return name.includes(query) || categoryLabel.includes(query) || desc.includes(query);
        });

        searchDropdown.innerHTML = "";

        if (matches.length === 0) {
            const empty = document.createElement("div");
            empty.className = "search-dropdown-empty";
            empty.textContent = `No products found for "${searchInput.value.trim()}"`;
            searchDropdown.appendChild(empty);
            searchDropdown.hidden = false;
            return;
        }

        matches.slice(0, 8).forEach(card => {
            const item = document.createElement("button");
            item.type = "button";
            item.className = "search-result-item";

            const imgSrc = card.dataset.image || "";
            const title = card.dataset.title || "";
            const categoryLabel = card.dataset.categoryLabel || "";
            const price = card.dataset.price || "0";

            item.innerHTML = `
                ${imgSrc ? `<img src="${imgSrc}" alt="${title}">` : ""}
                <div class="search-result-info">
                    <strong>${title}</strong>
                    <span>${categoryLabel}</span>
                </div>
                <span class="search-result-price">₹${price}</span>
            `;

            item.addEventListener("click", () => {
                selectedCategory = "";
                wishlistOnly = false;
                searchInput.value = title;
                searchDropdown.hidden = true;
                syncWishlistUI();
                applyFiltersAndSort();

                card.scrollIntoView({ behavior: "smooth", block: "center" });
                card.classList.remove("highlight-pulse");
                void card.offsetWidth;
                card.classList.add("highlight-pulse");
                setTimeout(() => card.classList.remove("highlight-pulse"), 1700);
            });

            searchDropdown.appendChild(item);
        });

        searchDropdown.hidden = false;
    }

    if (searchInput) {
        searchInput.addEventListener("input", () => {
            applyFiltersAndSort();
            renderSearchDropdown();
        });
        searchInput.addEventListener("focus", () => {
            if (searchInput.value.trim()) renderSearchDropdown();
        });
        searchInput.addEventListener("keydown", e => {
            if (e.key === "Enter") {
                e.preventDefault();
                if (searchDropdown) searchDropdown.hidden = true;
                document.getElementById("products")?.scrollIntoView({ behavior: "smooth" });
            }
        });
    }

    if (clearSearchBtn && searchInput) {
        clearSearchBtn.addEventListener("click", () => {
            searchInput.value = "";
            if (searchDropdown) searchDropdown.hidden = true;
            applyFiltersAndSort();
            searchInput.focus();
        });
    }

    document.addEventListener("click", e => {
        if (searchDropdown && searchBox && !searchBox.contains(e.target)) {
            searchDropdown.hidden = true;
        }
    });

    if (sortSelect) {
        sortSelect.addEventListener("change", applyFiltersAndSort);
    }

    filterPills.forEach(pill => {
        pill.addEventListener("click", () => {
            selectedCategory = pill.dataset.category || "";
            wishlistOnly = false;
            syncWishlistUI();
            applyFiltersAndSort();
        });
    });

    categoryCards.forEach(card => {
        card.addEventListener("click", () => {
            selectedCategory = card.dataset.category || "";
            wishlistOnly = false;
            syncWishlistUI();
            applyFiltersAndSort();
        });
    });

    resetLinks.forEach(btn => {
        btn.addEventListener("click", () => {
            selectedCategory = "";
            wishlistOnly = false;
            if (searchInput) searchInput.value = "";
            if (sortSelect) sortSelect.value = "featured";
            syncWishlistUI();
            applyFiltersAndSort();
        });
    });

    // Wishlist interactions
    document.querySelectorAll(".wishlist-btn").forEach(btn => {
        btn.addEventListener("click", e => {
            e.stopPropagation();
            const id = btn.dataset.wishlistId;
            if (wishlistIds.has(id)) {
                wishlistIds.delete(id);
                showToast("Removed from saved items");
            } else {
                wishlistIds.add(id);
                showToast("Saved to wishlist");
            }
            localStorage.setItem("shopease_wishlist", JSON.stringify([...wishlistIds]));
            syncWishlistUI();
            if (wishlistOnly) applyFiltersAndSort();
        });
    });

    if (wishlistFilterBtn) {
        wishlistFilterBtn.addEventListener("click", () => {
            if (!productGrid) {
                window.location.href = "/#products";
                return;
            }
            wishlistOnly = !wishlistOnly;
            syncWishlistUI();
            applyFiltersAndSort();
            document.getElementById("products")?.scrollIntoView({ behavior: "smooth" });
        });
    }

    // Quick View Modal
    const modal = document.getElementById("quickViewModal");
    const closeQuickView = document.getElementById("closeQuickView");
    const qvImage = document.getElementById("qvImage");
    const qvCategory = document.getElementById("qvCategory");
    const qvTitle = document.getElementById("qvTitle");
    const qvStock = document.getElementById("qvStock");
    const qvPrice = document.getElementById("qvPrice");
    const qvDescription = document.getElementById("qvDescription");
    const qvForm = document.getElementById("qvForm");
    const qvAddBtn = document.getElementById("qvAddBtn");

    function openQuickView(card) {
        if (!modal) return;
        const stock = parseInt(card.dataset.stock || "0", 10);
        if (qvImage) {
            qvImage.src = card.dataset.image || "";
            qvImage.alt = card.dataset.title || "";
        }
        if (qvCategory) qvCategory.textContent = card.dataset.categoryLabel || "";
        if (qvTitle) qvTitle.textContent = card.dataset.title || "";
        if (qvPrice) qvPrice.textContent = `₹${card.dataset.price || "0"}`;
        if (qvDescription) qvDescription.textContent = card.dataset.description || "";
        if (qvForm) qvForm.action = card.dataset.addUrl || "";

        if (qvStock) {
            qvStock.className = "stock-label";
            if (stock === 0) {
                qvStock.textContent = "Out of Stock";
                qvStock.classList.add("out");
            } else if (stock <= 12) {
                qvStock.textContent = `Only ${stock} left`;
                qvStock.classList.add("low");
            } else {
                qvStock.textContent = "In Stock";
            }
        }

        if (qvAddBtn) {
            qvAddBtn.disabled = stock === 0;
            qvAddBtn.textContent = stock > 0 ? "Add to Shopping Cart" : "Currently Unavailable";
        }

        modal.hidden = false;
        modal.setAttribute("aria-hidden", "false");
    }

    function hideQuickView() {
        if (!modal) return;
        modal.hidden = true;
        modal.setAttribute("aria-hidden", "true");
    }

    productCards.forEach(card => {
        card.querySelector(".quick-view-btn")?.addEventListener("click", () => openQuickView(card));
        card.querySelector(".product-title-trigger")?.addEventListener("click", () => openQuickView(card));
    });

    closeQuickView?.addEventListener("click", hideQuickView);
    modal?.addEventListener("click", e => {
        if (e.target === modal) hideQuickView();
    });
    document.addEventListener("keydown", e => {
        if (e.key === "Escape") {
            hideQuickView();
            if (searchDropdown) searchDropdown.hidden = true;
        }
    });

    // Newsletter form feedback
    const newsletterForm = document.getElementById("newsletterForm");
    newsletterForm?.addEventListener("submit", e => {
        e.preventDefault();
        newsletterForm.reset();
        showToast("Thanks for subscribing to ShopEase updates!");
    });

    // Auto-dismiss Django flash messages
    document.querySelectorAll(".flash-toast").forEach(el => {
        setTimeout(() => el.remove(), 3500);
    });

    syncWishlistUI();
    applyFiltersAndSort();
});
