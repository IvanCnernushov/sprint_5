from selenium.webdriver.common.by import By


# === ГЛАВНАЯ СТРАНИЦА ===
LOGIN_BUTTON_MAIN = (By.XPATH, "//button[text()='Войти в аккаунт']")  # Кнопка "Войти в аккаунт" на главной
PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")  # Кнопка "Личный кабинет" в хедере
CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")  # Кнопка "Конструктор" в хедере
LOGO = (By.CLASS_NAME, "AppHeader_header__logo__2D0X2")  # Логотип Stellar Burgers
ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")  # Кнопка "Оформить заказ" (индикатор авторизации)

# === КОНСТРУКТОР ===
BUNS_SECTION = (By.XPATH, "//span[text()='Булки']/parent::div")  # Раздел "Булки" в конструкторе
SAUCES_SECTION = (By.XPATH, "//span[text()='Соусы']/parent::div")  # Раздел "Соусы" в конструкторе
FILLINGS_SECTION = (By.XPATH, "//span[text()='Начинки']/parent::div")  # Раздел "Начинки" в конструкторе
ACTIVE_SECTION = (By.CLASS_NAME, "tab_tab_type_current__2BEPc")  # Активный раздел конструктора

# === СТРАНИЦА РЕГИСТРАЦИИ ===
REGISTER_NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following-sibling::input")  # Поле ввода имени
REGISTER_EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")  # Поле ввода email
REGISTER_PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")  # Поле ввода пароля
REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")  # Кнопка "Зарегистрироваться"
REGISTER_PAGE_TITLE = (By.XPATH, "//h2[text()='Регистрация']")  # Заголовок страницы регистрации
PASSWORD_ERROR = (By.XPATH, "//p[contains(@class, 'input__error')]")  # Сообщение об ошибке пароля

# === СТРАНИЦА ВХОДА ===
LOGIN_EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")  # Поле ввода email
LOGIN_PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")  # Поле ввода пароля
LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")  # Кнопка "Войти" на странице входа
LOGIN_PAGE_TITLE = (By.XPATH, "//h2[text()='Вход']")  # Заголовок страницы входа
REGISTER_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']")  # Ссылка "Зарегистрироваться"
RECOVER_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")  # Ссылка "Восстановить пароль"

# === СТРАНИЦА ВОССТАНОВЛЕНИЯ ПАРОЛЯ ===
RECOVER_LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")  # Ссылка "Войти" на странице восстановления
RECOVER_PAGE_TITLE = (By.XPATH, "//h2[text()='Восстановление пароля']")  # Заголовок страницы восстановления

# === ЛИЧНЫЙ КАБИНЕТ ===
PROFILE_LINK = (By.XPATH, "//a[text()='Профиль']")  # Ссылка "Профиль" в личном кабинете
LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")  # Кнопка "Выход" в личном кабинете