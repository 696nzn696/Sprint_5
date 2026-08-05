from selenium.webdriver.common.by import By

#АВТОРИЗАЦИЯ И ВХОД
BUTTON_LOGIN_ACCOUNT = (By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]")  # Кнопка "Войти в аккаунт"
BUTTON_LOGIN = (By.XPATH, "//button[text()='Войти']")  # Кнопка "Войти"
TEXT_LOGIN = (By.XPATH, "//h2[text()='Вход']") # Подзаголовок "Вход"
INPUT_PASSWORD_LOGIN = (By.CSS_SELECTOR, "input[type='password']")  # Поле "Пароль" в форме входа
LINK_LOGIN_FORM = (By.CSS_SELECTOR, "a[href='/login']")  # Переход на форму входа
LINK_FORGOT_PASSWORD = (By.CSS_SELECTOR, "a[href='/forgot-password']")  # Переход на форму восстановления пароля
EMAIL = (By.CSS_SELECTOR, "input[type='text']") # Поле ввода email
PASSWORD = (By.CSS_SELECTOR, "input[type='password']") # Поле ввода пароля
URL_BROWSER = "https://stellarburgers.education-services.ru/" # Ссылка для старта работы
BUTTON_PLACE_AN_ORDER = (By.XPATH, "//button[text()='Оформить заказ']") # Кнопка "Оформить заказ"


#РЕГИСТРАЦИЯ
LINK_REGISTER = (By.CSS_SELECTOR, "a[href='/register']")  # Переход на форму регистрации "Зарегистрироваться" по клику
INPUT_NAME_REGISTER = (By.NAME, "name")  # Поле ввода имени в форме регистрации
INPUT_EMAIL_REGISTER = (By.XPATH, '//fieldset[2]/div/div/input')  # Поле ввода email в форме регистрации
INPUT_PASSWORD_REGISTER = (By.XPATH, '//fieldset[3]/div/div/input')  # Поле ввода пароля в форме регистрации
BUTTON_REGISTER = (By.XPATH, "//button[text()='Зарегистрироваться']")  # Кнопка "Зарегистрироваться"
FROM_REGISTER = (By.CLASS_NAME, 'Auth_login__3hAey')
ERROR_INVALID_PASSWORD = (By.CSS_SELECTOR, "p.input__error.text_type_main-default")  # Сообщение об ошибке "Некорректный пароль" в регистрации

#ЛИЧНЫЙ КАБИНЕТ И ПРОФИЛЬ
LINK_ACCOUNT_HEADER = (By.XPATH, "//a[contains(@href, 'account')]")  # Ссылка "Личный Кабинет" в шапке сайта
LINK_ACCOUNT = (By.XPATH, "//a[@href='/account']")  # Переход в "Личный Кабинет" по клику
CONTAINER_ACCOUNT = (By.CSS_SELECTOR, "a[href='/account/profile']")  # Контент личного кабинета
BUTTON_LOGOUT = (By.XPATH, "//button[text()='Выход']")  # Кнопка "Выйти" в личном кабинете
FORM_PROFILE = (By.CLASS_NAME, "Profile_profileList__3vTor")  # Форма профиля в личном кабинете
URL_LOGIN = "https://stellarburgers.education-services.ru/login"

#КОНСТРУКТОР БУРГЕРОВ
LINK_CONSTRUCTOR = (By.XPATH, "//a[contains(@href, 'constructor') or .//p[text()='Конструктор']]")  # Кнопка/ссылка "Конструктор"
SECTION_BUILD_BURGER = (By.XPATH, "//h1[text()='Соберите бургер']")  # Секция с бургером — надпись "Соберите бургер"
SECTION_FILLINGS = (By.XPATH, "//span[contains(text(), 'Начинки')]/parent::div[contains(@class, 'tab_tab__')]")  # Раздел "Начинки" в Конструкторе
SECTION_SAUCES = (By.XPATH, "//span[contains(text(), 'Соусы')]/parent::div[contains(@class, 'tab_tab__')]")  # Раздел "Соусы" в Конструкторе
SECTION_BUNS = (By.XPATH, "//span[contains(text(), 'Булки')]/parent::div[contains(@class, 'tab_tab__')]")  # Раздел "Булки" в Конструкторе
SECTION_BUNS_ACTIVE = (By.XPATH, "//span[contains(text(), 'Булки')]/parent::div[contains(@class, 'tab_tab_type_current')]")
