from selenium.webdriver.common.by import By

# ---------- Адреса страниц ----------
BASE_URL = 'https://stellarburgers.education-services.ru'  # Главная страница
LOGIN_URL = BASE_URL + '/login'  # Страница входа
REGISTER_URL = BASE_URL + '/register'  # Страница регистрации
FORGOT_PASSWORD_URL = BASE_URL + '/forgot-password'  # Страница восстановления пароля

# ---------- Шапка сайта (есть на всех страницах) ----------
HEADER_PERSONAL_ACCOUNT_LINK = (By.XPATH, "//a[@href='/account']")  # Ссылка «Личный Кабинет» в шапке
HEADER_CONSTRUCTOR_LINK = (By.XPATH, "//p[text()='Конструктор']")  # Ссылка «Конструктор» в шапке
HEADER_LOGO = (By.XPATH, "//div[contains(@class,'logo')]/a")  # Логотип Stellar Burgers в шапке

# ---------- Главная страница (конструктор) ----------
MAIN_PAGE_TITLE = (By.XPATH, "//h1[text()='Соберите бургер']")  # Заголовок «Соберите бургер»
MAIN_LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")  # Кнопка «Войти в аккаунт» (пользователь не вошёл)
MAIN_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")  # Кнопка «Оформить заказ» (видна только после входа)

CONSTRUCTOR_TAB_BUNS = (By.XPATH, "//span[text()='Булки']/parent::div")  # Вкладка «Булки»
CONSTRUCTOR_TAB_SAUCES = (By.XPATH, "//span[text()='Соусы']/parent::div")  # Вкладка «Соусы»
CONSTRUCTOR_TAB_FILLINGS = (By.XPATH, "//span[text()='Начинки']/parent::div")  # Вкладка «Начинки»

CONSTRUCTOR_TAB_BUNS_ACTIVE = (By.XPATH, "//div[contains(@class,'tab_tab_type_current')]/span[text()='Булки']")  # Выбранная вкладка «Булки»
CONSTRUCTOR_TAB_SAUCES_ACTIVE = (By.XPATH, "//div[contains(@class,'tab_tab_type_current')]/span[text()='Соусы']")  # Выбранная вкладка «Соусы»
CONSTRUCTOR_TAB_FILLINGS_ACTIVE = (By.XPATH, "//div[contains(@class,'tab_tab_type_current')]/span[text()='Начинки']")  # Выбранная вкладка «Начинки»

# ---------- Страница входа ----------
LOGIN_PAGE_TITLE = (By.XPATH, "//h2[text()='Вход']")  # Заголовок «Вход»
LOGIN_EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")  # Поле «Email»
LOGIN_PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")  # Поле «Пароль»
LOGIN_SUBMIT_BUTTON = (By.XPATH, "//button[text()='Войти']")  # Кнопка «Войти»

# ---------- Страница регистрации ----------
REGISTER_NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following-sibling::input")  # Поле «Имя»
REGISTER_EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")  # Поле «Email»
REGISTER_PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")  # Поле «Пароль»
REGISTER_SUBMIT_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")  # Кнопка «Зарегистрироваться»
REGISTER_LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")  # Ссылка «Войти» под формой регистрации
REGISTER_PASSWORD_ERROR = (By.XPATH, "//p[text()='Некорректный пароль']")  # Ошибка «Некорректный пароль»

# ---------- Страница восстановления пароля ----------
FORGOT_LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")  # Ссылка «Войти» под формой восстановления пароля

# ---------- Личный кабинет ----------
PROFILE_LINK = (By.XPATH, "//a[text()='Профиль']")  # Ссылка «Профиль» в меню личного кабинета
PROFILE_LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход' or text()='Выйти']")  # Кнопка выхода из аккаунта
