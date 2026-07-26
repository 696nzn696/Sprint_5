(By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]") #Кнопка "Войти в аккаунт"
(By.CSS_SELECTOR, "a[href='/register']") #Переход на форму регистрации "Зарегистрироваться" по клику
(By.NAME, "name") #Поле ввода имени в форме регистрации
(By.XPATH, '//fieldset[2]/div/div/input') #Поле ввода email в форме регистрации
(By.XPATH, '//fieldset[3]/div/div/input') #Поле ввода пароля в форме регистрации
(By.XPATH, "//button[text()='Зарегистрироваться']") #Кнопка "Зарегистрироваться"
(By.CSS_SELECTOR, "p.input__error.text_type_main-default") #Сообщение об ошибке "Некорректный пароль" в регистрации
(By.CLASS_NAME, "Account_container__ExvtM") #Контент личного кабинета
(By.XPATH, "//a[contains(@href, 'account')]") #Ссылка "Личный Кабинет" в шапке сайта
(By.XPATH, "//a[contains(@href, 'constructor') or .//p[text()='Конструктор']]") #Кнопка/ссылка "Конструктор"
(By.XPATH, "//h1[text()='Соберите бургер']") #Секция с бургером - надпись "Соберите бургер"
(By.CLASS_NAME, "Auth_form__3G1ZM") #Форма регистрации
(By.XPATH, "//button[text()='Войти']") #Кнопка "Войти"
(By.CSS_SELECTOR, "input[type='password']") #Поле "Пароль" в форме входа
(By.XPATH, "//a[@href='/account']") #Переход в "Личный Кабинет" по клику
(By.XPATH, "//button[text()='Выход']") #Кнопка "Выйти" в личном кабинете
(By.CLASS_NAME, "Profile_profileList__3vTor") #Форма профиля в личном кабинете
(By.CSS_SELECTOR, "a[href='/login']") #Переход на форму входа
(By.CSS_SELECTOR, "a[href='/forgot-password']") #Переход на форму Востановления пароля
(By.XPATH, "//span[contains(text(), 'Начинки')]") #Раздел "Начинки" в Конструкторе
(By.XPATH, "//span[contains(text(), 'Соусы')]") #Раздел "Соусы" в Конструкторе
(By.XPATH, "//span[contains(text(), 'Булки')]") #Раздел "Булки" в Конструкторе
