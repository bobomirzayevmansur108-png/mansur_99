<!DOCTYPE html>
<html lang="uz">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>Usta Mansur</title>
  <script src="https://telegram.org/js/telegram-web-app.js"></script>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }
    body { background: #f6f7f9; color: #1a1a1a; padding-bottom: 100px; }
    .header { display: flex; justify-content: space-between; align-items: center; padding: 12px 16px; background: #fff; position: sticky; top: 0; z-index: 10; gap: 8px; }
    .addr-pill { background: #f1f2f4; padding: 8px 12px; border-radius: 20px; font-size: 13px; font-weight: 600; max-width: 60%; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; cursor: pointer; }
    .top-actions { display: flex; gap: 8px; flex-shrink: 0; }
    .circle-btn { background: #f1f2f4; border: none; padding: 8px 12px; border-radius: 20px; font-weight: 700; font-size: 13px; position: relative; cursor: pointer; }
    .badge { position: absolute; top: -4px; right: -4px; background: #ff3b30; color: #fff; font-size: 10px; min-width: 16px; height: 16px; padding: 0 4px; border-radius: 99px; display: flex; align-items: center; justify-content: center; }
    .search-box { padding: 8px 16px; background: #fff; }
    .search-input-wrap { display: flex; align-items: center; background: #f1f2f4; border-radius: 14px; padding: 6px 12px; }
    .search-input-wrap input { border: none; background: transparent; flex: 1; padding: 6px; font-size: 14px; outline: none; }
    .search-go { background: #1a1a1a; color: #fff; border: none; width: 30px; height: 30px; border-radius: 50%; font-weight: bold; cursor: pointer; }
    .banner { margin: 14px 16px; background: linear-gradient(135deg, #ffd426 0%, #ffb800 100%); border-radius: 18px; padding: 18px; }
    .banner h2 { font-size: 26px; font-weight: 800; }
    .banner p { font-size: 13px; margin: 4px 0 10px; font-weight: 500; }
    .promo { display: inline-block; background: #1a1a1a; color: #ffd426; padding: 4px 10px; border-radius: 8px; font-size: 12px; font-weight: 700; }
    .section-title { display: flex; justify-content: space-between; align-items: center; padding: 8px 16px; }
    .section-title h3 { font-size: 19px; font-weight: 700; }
    .grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 12px; padding: 8px 16px; }
    .card { background: #fff; border-radius: 16px; padding: 14px; box-shadow: 0 2px 8px rgba(0,0,0,0.04); cursor: pointer; display: flex; flex-direction: column; justify-content: space-between; transition: transform 0.12s ease; }
    .card:active { transform: scale(0.98); }
    .card-icon { font-size: 34px; margin-bottom: 10px; }
    .card-title { font-size: 15px; font-weight: 700; margin-bottom: 4px; }
    .card-price { font-size: 12px; color: #666; }
    .empty-search { grid-column: 1 / -1; text-align: center; padding: 24px 12px; color: #666; font-size: 14px; background: #fff; border-radius: 16px; }
    .diag-card { margin: 14px 16px; background: #ffe047; border-radius: 18px; padding: 16px; display: flex; justify-content: space-between; align-items: center; cursor: pointer; }
    .diag-tag { font-size: 10px; font-weight: 700; color: #5c4b00; }
    .diag-title { font-size: 18px; font-weight: 800; margin: 4px 0 10px; }
    .price-pill { background: #fff; border: none; padding: 8px 14px; border-radius: 20px; font-weight: 700; font-size: 13px; }
    .bottom-nav { position: fixed; bottom: 12px; left: 16px; right: 16px; background: #1c1c1e; border-radius: 30px; display: flex; justify-content: space-around; padding: 8px; z-index: 20; }
    .nav-item { color: #9a9a9e; text-align: center; font-size: 11px; flex: 1; padding: 6px; border-radius: 22px; cursor: pointer; }
    .nav-item.active { background: #ffd426; color: #1a1a1a; font-weight: 700; }
    .nav-icon { font-size: 18px; display: block; margin-bottom: 2px; }
    .modal { display: none; position: fixed; inset: 0; background: rgba(0,0,0,0.5); z-index: 30; align-items: flex-end; }
    .modal.open { display: flex; }
    .modal-body { background: #fff; width: 100%; border-radius: 24px 24px 0 0; padding: 20px; max-height: 88vh; overflow-y: auto; }
    .modal-header { display: flex; justify-content: space-between; align-items: flex-start; gap: 10px; margin-bottom: 10px; }
    .modal-header h3 { font-size: 17px; line-height: 1.3; word-break: break-word; }
    .close-btn { border: none; background: #eee; width: 30px; height: 30px; border-radius: 50%; font-weight: bold; flex-shrink: 0; cursor: pointer; }
    .input-field { width: 100%; padding: 12px; border: 1px solid #ddd; border-radius: 12px; margin: 6px 0 12px; font-size: 14px; }
    .submit-btn { width: 100%; background: #ffd426; color: #1a1a1a; border: none; padding: 14px; border-radius: 14px; font-size: 16px; font-weight: 700; cursor: pointer; }
    .cart-item { display: flex; justify-content: space-between; align-items: center; background: #f6f7f9; padding: 10px 12px; border-radius: 12px; margin-bottom: 8px; gap: 8px; }
    .qty-controls { display: flex; align-items: center; gap: 6px; flex-shrink: 0; }
    .qty-btn { background: #e5e7eb; color: #1a1a1a; border: none; width: 26px; height: 26px; border-radius: 8px; font-weight: 700; font-size: 14px; cursor: pointer; }
    .qty-val { font-size: 13px; font-weight: 700; min-width: 18px; text-align: center; }
    .remove-btn { background: #ffe5e5; color: #d92d20; border: none; padding: 6px 8px; border-radius: 8px; font-size: 12px; font-weight: 600; cursor: pointer; flex-shrink: 0; }
    .chips { display: flex; gap: 8px; flex-wrap: wrap; margin: 6px 0 12px; }
    .chip { background: #f1f2f4; border: 1px solid #e2e4e8; padding: 8px 12px; border-radius: 12px; font-size: 13px; font-weight: 600; cursor: pointer; }
    .chip.active { background: #ffd426; border-color: #eab308; color: #1a1a1a; }
    .promo-row { display: flex; gap: 8px; margin: 6px 0 8px; }
    .promo-row input { margin: 0; flex: 1; }
    .apply-btn { background: #1a1a1a; color: #ffd426; border: none; padding: 0 14px; border-radius: 12px; font-weight: 700; font-size: 13px; cursor: pointer; }
    .promo-msg { font-size: 12px; margin-bottom: 12px; font-weight: 600; }
    .history-card { background: #fff; border-radius: 16px; padding: 14px; margin-bottom: 10px; box-shadow: 0 2px 8px rgba(0,0,0,0.04); }
    .history-top { display: flex; justify-content: space-between; align-items: flex-start; gap: 8px; margin-bottom: 6px; }
    .status-pill { background: #fef3c7; color: #92400e; padding: 3px 9px; border-radius: 10px; font-size: 11px; font-weight: 700; flex-shrink: 0; }
    .toast { position: fixed; top: 66px; left: 50%; transform: translateX(-50%); background: #1c1c1e; color: #ffd426; padding: 9px 16px; border-radius: 20px; font-size: 13px; font-weight: 700; z-index: 40; opacity: 0; pointer-events: none; transition: opacity 0.2s ease; max-width: 90%; text-align: center; }
    .toast.show { opacity: 1; }
  </style>
</head>
<body>
  <div class="toast" id="toastBox"></div>

  <div class="header">
    <div class="addr-pill" onclick="openAddrModal()">📍 <span id="userAddr">Manzilni kiriting</span> ▾</div>
    <div class="top-actions">
      <button class="circle-btn" id="langBtn" onclick="toggleLang()">UZ</button>
      <button class="circle-btn" onclick="openCartModal()">🛒 <span class="badge" id="cartCount">0</span></button>
    </div>
  </div>

  <div class="search-box">
    <div class="search-input-wrap">
      <span>🔍</span>
      <input type="text" id="searchInput" placeholder="Pol, patalok, steshka, tom..." onkeyup="filterServices()" />
      <button class="search-go" onclick="filterServices()">→</button>
    </div>
  </div>

  <div id="tab-asosiy">
    <div class="banner">
      <h2 id="bannerTitle">50 000 so‘m</h2>
      <p id="bannerSub">Birinchi chaqiruv uchun chegirma</p>
      <span class="promo" id="bannerPromo">Promokod: MANSUR50</span>
    </div>

    <div class="section-title">
      <h3 id="catTitle">Kategoriyalar</h3>
      <span style="font-size:13px;color:#666;">Usta Mansur</span>
    </div>

    <div class="grid" id="serviceGrid"></div>

    <div class="diag-card" id="diagCard" onclick="addDiagToCart()">
      <div>
        <div class="diag-tag" id="diagTag">NIMA BUZILGANINI BILMAYMAN</div>
        <div class="diag-title" id="diagTitle">Diagnostika: Usta ko‘rigi</div>
        <button class="price-pill" id="diagPriceBtn">50 000 so‘m →</button>
      </div>
      <div style="font-size:48px;">👷‍♂️</div>
    </div>
  </div>

  <div id="tab-takliflar" style="display:none; padding:20px 16px;">
    <h3 id="offersTitle">Maxsus takliflar</h3>
    <div class="banner" style="margin:14px 0;">
      <h2 id="offerBannerTitle">10% Chegirma</h2>
      <p id="offerBannerSub">To‘liq xonadon remonti uchun</p>
      <span class="promo" id="offerPromo">Usta Mansur kafolati</span>
    </div>
  </div>

  <div id="tab-buyurtmalar" style="display:none; padding:20px 16px;">
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:14px;">
      <h3 id="ordersHistoryTitle">Buyurtmalarim</h3>
      <button class="circle-btn" id="newOrderFromTabBtn" onclick="openOrderModal(I18N[currentLang].newOrder)">+ Yangi</button>
    </div>
    <div id="orderHistoryList"></div>
  </div>

  <div id="tab-profil" style="display:none; padding:20px 16px;">
    <h3 id="profileTitle">Usta Mansur Xizmati</h3>
    <p id="profileDesc" style="margin-top:10px; color:#555; line-height:1.5;">
      Barcha turdagi uy ta'mirlash ishlari sifatli va kafolatli bajariladi.<br><br>
      📞 Bog‘lanish: <b>+998 93 970 30 88</b>
    </p>
  </div>

  <!-- Manzil modal oynasi -->
  <div class="modal" id="addrModal">
    <div class="modal-body">
      <div class="modal-header">
        <h3 id="addrModalTitle">Manzilni kiriting</h3>
        <button class="close-btn" onclick="closeModal('addrModal')">✕</button>
      </div>
      <label id="addrModalLabel" style="font-size:13px; font-weight:600;">Tuman, ko‘cha yoki mo‘ljal:</label>
      <input type="text" id="addrSaveInput" class="input-field" placeholder="Masalan: Chilonzor 5-kvartal, 12-uy" />
      <button class="submit-btn" id="addrSaveBtn" onclick="saveAddress()">📍 Manzilni saqlash</button>
    </div>
  </div>

  <!-- Savat modal oynasi -->
  <div class="modal" id="cartModal">
    <div class="modal-body">
      <div class="modal-header">
        <h3 id="cartModalTitle">Savatingiz</h3>
        <button class="close-btn" onclick="closeModal('cartModal')">✕</button>
      </div>
      <div id="cartItemsList" style="margin-bottom:14px;"></div>
      <button class="submit-btn" id="cartCheckoutBtn" onclick="proceedFromCart()">Buyurtmani rasmiylashtirish →</button>
    </div>
  </div>

  <!-- Buyurtma modal oynasi -->
  <div class="modal" id="orderModal">
    <div class="modal-body">
      <div class="modal-header">
        <h3 id="modalTitle">Buyurtma berish</h3>
        <button class="close-btn" onclick="closeModal('orderModal')">✕</button>
      </div>
      <p id="modalPrice" style="color:#666; font-size:13px; margin-bottom:10px;"></p>

      <label id="phoneLabel" style="font-size:13px; font-weight:600;">Telefon raqamingiz:</label>
      <input type="tel" id="phoneInput" class="input-field" placeholder="+998 90 123 45 67" />

      <label id="timeLabel" style="font-size:13px; font-weight:600;">Qulay vaqt:</label>
      <div class="chips">
        <button type="button" class="chip active" id="chipToday" onclick="selectTimePreset('today', this)">Bugun</button>
        <button type="button" class="chip" id="chipTomorrow" onclick="selectTimePreset('tomorrow', this)">Ertaga</button>
        <button type="button" class="chip" id="chipCustom" onclick="selectTimePreset('custom', this)">Boshqa vaqt</button>
      </div>
      <input type="text" id="customTimeInput" class="input-field" style="display:none;" placeholder="Masalan: Ertaga soat 14:00 da" />

      <label id="promoLabel" style="font-size:13px; font-weight:600;">Promokod:</label>
      <div class="promo-row">
        <input type="text" id="promoInput" class="input-field" placeholder="MANSUR50" />
        <button type="button" class="apply-btn" id="applyPromoBtn" onclick="applyPromoCode()">Qo‘llash</button>
      </div>
      <div class="promo-msg" id="promoMsg"></div>

      <label id="addrLabel" style="font-size:13px; font-weight:600;">Manzil va muammo tavsifi:</label>
      <input type="text" id="addressInput" class="input-field" placeholder="Masalan: Chilonzor 5-kvartal, kran almashtirish" />

      <button class="submit-btn" id="orderSubmitBtn" onclick="sendOrder()">✅ Usta chaqirish</button>
    </div>
  </div>

  <div class="bottom-nav">
    <div class="nav-item active" id="navTabAsosiy" onclick="switchTab('asosiy', this)"><span class="nav-icon">🏠</span><span id="navHome">Asosiy</span></div>
    <div class="nav-item" id="navTabTakliflar" onclick="switchTab('takliflar', this)"><span class="nav-icon">🏷️</span><span id="navOffers">Takliflar</span></div>
    <div class="nav-item" id="navTabBuyurtmalar" onclick="switchTab('buyurtmalar', this)"><span class="nav-icon">📋</span><span id="navOrder">Buyurtma</span></div>
    <div class="nav-item" id="navTabProfil" onclick="switchTab('profil', this)"><span class="nav-icon">👤</span><span id="navProfile">Profil</span></div>
  </div>

  <script>
    const tg = window.Telegram.WebApp;
    tg.expand();

    const PROMOS = {
      "MANSUR50": { uz: "50 000 so‘m chegirma qo‘llandi (MANSUR50)", ru: "Применена скидка 50 000 сум (MANSUR50)" },
      "USTA10": { uz: "10% chegirma qo‘llandi (USTA10)", ru: "Применена скидка 10% (USTA10)" }
    };

    const I18N = {
      uz: {
        langBtn: "UZ",
        defaultAddr: "Manzilni kiriting",
        searchPlaceholder: "Pol, patalok, steshka, tom...",
        emptySearch: "Bunday xizmat topilmadi. Boshqa so‘z bilan qidiring.",
        addedToCartToast: "Savatga qo‘shildi! Yana tanlang yoki 🛒 ni bosing.",
        bannerTitle: "50 000 so‘m",
        bannerSub: "Birinchi chaqiruv uchun chegirma",
        bannerPromo: "Promokod: MANSUR50",
        catTitle: "Kategoriyalar",
        diagTag: "NIMA BUZILGANINI BILMAYMAN",
        diagTitle: "Diagnostika: Usta ko‘rigi",
        diagPriceBtn: "50 000 so‘m →",
        diagName: "🔎 Diagnostika va ko‘rik",
        diagPrice: "50 000 so‘m",
        offersTitle: "Maxsus takliflar",
        offerBannerTitle: "10% Chegirma",
        offerBannerSub: "To‘liq xonadon remonti uchun",
        offerPromo: "Usta Mansur kafolati",
        ordersHistoryTitle: "Buyurtmalarim",
        newOrderFromTabBtn: "+ Yangi",
        noOrdersHistory: "Hali buyurtmalar yo‘q. Xizmat tanlab, usta chaqiring.",
        statusSent: "Yuborildi",
        profileTitle: "Usta Mansur Xizmati",
        profileDesc: "Barcha turdagi uy ta'mirlash ishlari sifatli va kafolatli bajariladi.<br><br>📞 Bog‘lanish: <b>+998 93 970 30 88</b>",
        addrModalTitle: "Manzilni kiriting",
        addrModalLabel: "Tuman, ko‘cha yoki mo‘ljal:",
        addrSavePlaceholder: "Masalan: Chilonzor 5-kvartal, 12-uy",
        addrSaveBtn: "📍 Manzilni saqlash",
        cartModalTitle: "Savatingiz",
        cartEmpty: "Savat hozircha bo‘sh. Kategoriyalardan xizmat tanlang.",
        removeBtn: "O‘chirish",
        cartCheckoutBtn: "Buyurtmani rasmiylashtirish →",
        newOrder: "Yangi buyurtma",
        phoneLabel: "Telefon raqamingiz:",
        phonePlaceholder: "+998 90 123 45 67",
        timeLabel: "Qulay vaqt:",
        chipToday: "Bugun",
        chipTomorrow: "Ertaga",
        chipCustom: "Boshqa vaqt",
        customTimePlaceholder: "Masalan: Ertaga soat 14:00 da",
        promoLabel: "Promokod:",
        promoPlaceholder: "MANSUR50",
        applyPromoBtn: "Qo‘llash",
        promoInvalid: "Bunday promokod topilmadi. Sinab ko‘ring: MANSUR50",
        promoEmpty: "Promokod kiriting.",
        addrLabel: "Manzil va muammo tavsifi:",
        addrPlaceholder: "Masalan: Chilonzor 5-kvartal, kran almashtirish",
        orderSubmitBtn: "✅ Usta chaqirish",
        navHome: "Asosiy",
        navOffers: "Takliflar",
        navOrder: "Buyurtma",
        navProfile: "Profil",
        alertAddr: "Manzilni kiriting!",
        alertPhone: "Telefon raqamini to‘g‘ri kiriting! Masalan: +998 90 123 45 67",
        alertCustomTime: "Qulay vaqt yoki sanani yozing!",
        alertOrderAddr: "Manzil va muammo tavsifini kiriting!",
        selectedPrefix: "Tanlangan xizmatlar (",
        selectedSuffix: " ta): ",
        metaTime: "Vaqt",
        metaPromo: "Promokod"
      },
      ru: {
        langBtn: "RU",
        defaultAddr: "Введите адрес",
        searchPlaceholder: "Пол, потолок, стяжка, крыша...",
        emptySearch: "Услуга не найдена. Попробуйте другой запрос.",
        addedToCartToast: "Добавлено в корзину! Выберите ещё или откройте 🛒.",
        bannerTitle: "50 000 сум",
        bannerSub: "Скидка на первый вызов",
        bannerPromo: "Промокод: MANSUR50",
        catTitle: "Категории",
        diagTag: "НЕ ЗНАЮ, ЧТО СЛОМАЛОСЬ",
        diagTitle: "Диагностика: Осмотр мастера",
        diagPriceBtn: "50 000 сум →",
        diagName: "🔎 Диагностика и осмотр",
        diagPrice: "50 000 сум",
        offersTitle: "Специальные предложения",
        offerBannerTitle: "Скидка 10%",
        offerBannerSub: "На полный ремонт квартиры",
        offerPromo: "Гарантия Уста Мансур",
        ordersHistoryTitle: "Мои заявки",
        newOrderFromTabBtn: "+ Новая",
        noOrdersHistory: "Заявок пока нет. Выберите услугу и вызовите мастера.",
        statusSent: "Отправлено",
        profileTitle: "Сервис Уста Мансур",
        profileDesc: "Все виды домашнего ремонта выполняются качественно и с гарантией.<br><br>📞 Связь: <b>+998 93 970 30 88</b>",
        addrModalTitle: "Введите адрес",
        addrModalLabel: "Район, улица или ориентир:",
        addrSavePlaceholder: "Например: Чиланзар 5-квартал, дом 12",
        addrSaveBtn: "📍 Сохранить адрес",
        cartModalTitle: "Ваша корзина",
        cartEmpty: "Корзина пока пуста. Выберите услугу из категорий.",
        removeBtn: "Удалить",
        cartCheckoutBtn: "Оформить заявку →",
        newOrder: "Новая заявка",
        phoneLabel: "Ваш номер телефона:",
        phonePlaceholder: "+998 90 123 45 67",
        timeLabel: "Удобное время:",
        chipToday: "Сегодня",
        chipTomorrow: "Завтра",
        chipCustom: "Другое время",
        customTimePlaceholder: "Например: Завтра в 14:00",
        promoLabel: "Промокод:",
        promoPlaceholder: "MANSUR50",
        applyPromoBtn: "Применить",
        promoInvalid: "Промокод не найден. Попробуйте: MANSUR50",
        promoEmpty: "Введите промокод.",
        addrLabel: "Адрес и описание проблемы:",
        addrPlaceholder: "Например: Чиланзар 5-квартал, замена крана",
        orderSubmitBtn: "✅ Вызвать мастера",
        navHome: "Главная",
        navOffers: "Акции",
        navOrder: "Заявка",
        navProfile: "Профиль",
        alertAddr: "Введите адрес!",
        alertPhone: "Введите корректный номер телефона! Например: +998 90 123 45 67",
        alertCustomTime: "Укажите удобное время или дату!",
        alertOrderAddr: "Введите адрес и описание проблемы!",
        selectedPrefix: "Выбранные услуги (",
        selectedSuffix: "): ",
        metaTime: "Время",
        metaPromo: "Промокод"
      }
    };

    const SERVICES = [
      {
        id: "electro",
        icon: "⚡",
        search: "elektromontaj rozetka qandil avtomat svet электромонтаж розетка люстра автомат свет",
        uz: { name: "⚡ Elektromontaj", title: "Elektromontaj", price: "50 000 so‘mdan" },
        ru: { name: "⚡ Электромонтаж", title: "Электромонтаж", price: "от 50 000 сум" }
      },
      {
        id: "santex",
        icon: "🚰",
        search: "santexnika kran truba rakovina unitaz сантехника кран труба раковина унитаз",
     
