# Declare characters
define e = Character("Елена", color="#06E10F")
define m = Character("Мария", color="#E16F01")

# Images
# Define your character sprites.
# Format: "character_name" "path/to/sprite_name.png"
image erika_happy = "images/erika_happy.png"
image erika_thinking = "images/erika_thinking.png"
image mark_confused = "images/mark_confused.png"
image mark_interested = "images/mark_interested.png"

# Define your backgrounds with specific size 1920x1080.
# background kitchen
image bg kitchen = im.Scale("images/bg_kitchen.jpg", 1920, 1080)
image logo = im.Scale("images/logo.jpg", 1920, 1080)
# background phone
image bg phone = im.Scale("images/bg_phone.jpg", 1920, 1080)
# background thinking
image bg thinking = im.Scale("images/bg_thinking.jpg", 1920, 1080)

# List of backgrounds for cycling
define backgrounds = ["bg kitchen", "bg phone", "bg thinking"]
define current_bg_index = 0

# The game starts here.
label start:
    scene back
    show logo at truecenter
    with dissolve 
    $ renpy.pause(2.5)
    hide logo
    play music "audio/bd_musik.mp3"
    
    # Scene 1: Uncertainty
    scene bg kitchen
    show erika_happy at left with dissolve
    e "Ну что, Маш?"
    e "Как успехи с этим избирательным участком?"
    hide erika_happy
    show erika_thinking at left with dissolve

    e "Ты уже нашла, где голосовать?"
    with dissolve

    # Марк отвечает, оставаясь в растерянном состоянии
    hide mark_confused
    show mark_confused at center with dissolve
    hide erika_thinking
    show erika_happy at left  with dissolve

    m "Вот именно, Леночка, не нашла. Я уже полчаса пытаюсь разобраться. Кажется, эти выборы — целая квест-комната, только вместо сокровищ — бюллетень."
    with dissolve

    # Эрика меняет эмоцию и появляется
    hide erika_happy
    show erika_thinking at left  with dissolve

    e "Не так страшно, как кажется. Главное — знать, куда смотреть. У тебя есть доступ к интернету?"
    with dissolve

    # Марк отвечает, эмоция меняется
    hide mark_confused
    show mark_interested at center with dissolve
    m "Да, конечно. Но… есть нюансы. Я даже не уверена, какой у меня адрес регистрации, если честно. Мы с родителями недавно переехали."
    with dissolve

    # Эрика задумывается, меняет эмоцию
    hide erika_happy
    show erika_thinking at left with dissolve
    e "Понятно. Это немного усложняет, но не делает задачу невыполнимой. Давай начнем с самого простого. Мы можем попробовать найти участок онлайн. Готова?"
    with dissolve

    # Марк готов, но все еще немного обеспокоен
    hide mark_interested
    show mark_confused at center with dissolve
    m "Готова. На что будем смотреть?"
    with dissolve

    # Переходим к блоку выбора
    jump choose_path
# Метка для выбора пути (главный цикл)
label choose_path:

    # Scene 2: Path through "Gosuslugi" - Main Path (now part of the choice)
    # Эрика предлагает, Марк "действует" и получает результат.
    hide erika_thinking
    show erika_happy at left with dissolve
    e "Итак, первый и самый удобный способ — через портал \"Госуслуги\". Ты авторизована там?"
    with dissolve

    hide mark_confused
    show mark_interested at center with dissolve
    m "Думаю, да. У меня там учетная запись, вроде бы подтвержденная."
    with dissolve

    hide erika_happy
    show erika_happy at left with dissolve
    e "Отлично! Тогда войди в свою учетную запись и на главной странице найди строку поиска. Введи туда слово \"выборы\"."
    with dissolve

    hide mark_interested
    show mark_confused at center with dissolve
    m "Ага, вот! Система предлагает \"Мой участок\" и \"Выборы\". Куда кликать?"
    with dissolve

    # Здесь будет меню выбора
    menu:
        "Кликнуть на \"Мой участок\"":
            jump gosudlugi_my_uchastok

        "Спросить, куда кликать":
            jump gosudlugi_ask_where


# Ветка: Выбрано "Мой участок"
label gosudlugi_my_uchastok:


    hide erika_thinking
    show erika_happy at left with dissolve
    e "Отлично, ты молодец!"
    with dissolve


    hide mark_confused
    show mark_interested at center with dissolve
    m "Ого! Тут написано: \"Участок № 123, адрес: ул. Солнечная, д. 5, школа № 7\". Это… это всё?"
    with dissolve

    hide erika_happy
    show erika_happy at left with dissolve
    e "Да, это всё! Теперь ты знаешь, где твой участок. Всё просто, когда знаешь, как искать."
    with dissolve

    hide mark_interested
    show mark_interested at center with dissolve
    m "Невероятно. Я думала, это будет сложнее. Спасибо, Лена!"
    with dissolve

  
    hide erika_happy
    show erika_thinking at left with dissolve
    e "Всегда пожалуйста. Но это был самый простой вариант."
    e " Что, если бы у тебя не было подтвержденной учетной записи, или ты не помнила бы свой адрес регистрации?"
    with dissolve

    hide mark_interested
    show mark_confused at center with dissolve
    m "Хм, вот тут уже сложнее."
    with dissolve

    jump alternative_path # Переходим к альтернативному пути


# Ветка: Марк спросил, куда кликать
label gosudlugi_ask_where:

   
    hide erika_thinking
    show erika_happy at left with dissolve
    e "Выбирай \"Мой участок\". Это самый прямой путь."
    with dissolve

    hide mark_confused
    show mark_interested at center with dissolve
    m "Ого! Тут написано: \"Участок № 123, адрес: ул. Солнечная, д. 5, школа № 7\". Это… это всё?"
    with dissolve

   
    hide erika_happy
    show erika_happy at left with dissolve
    e "Да, это всё! Теперь ты знаешь, где твой участок. Всё просто, когда знаешь, как искать."
    with dissolve

    hide mark_interested
    show mark_confused at center with dissolve
    m "Невероятно. Я думала, это будет сложнее. Спасибо!"
    with dissolve

    hide erika_happy
    show erika_thinking at left with dissolve
    e "Всегда пожалуйста. Но это был самый простой вариант."
    e " Что, если бы у тебя не было подтвержденной учетной записи, или ты не помнила бы свой адрес регистрации?"
    with dissolve

    hide mark_confused
    show mark_interested at center with dissolve
    m "Хм, вот тут уже сложнее."
    with dissolve

    jump alternative_path # Переходим к альтернативному пути


# Альтернативный путь (поиск без Госуслуг)
label alternative_path:

    
    hide erika_thinking
    show erika_happy at left with dissolve
    e "Не переживай, есть и другие способы. Например, можно напрямую обратиться к официальному ресурсу — сайту Центральной избирательной комиссии. Он всегда предоставляет актуальную информацию."
    with dissolve

    hide mark_interested
    show mark_confused at center with dissolve
    m "А как там искать?"
    with dissolve

    hide erika_happy
    show erika_happy at left with dissolve
    e "Открой сайт cikrf.ru. В верхнем меню найди раздел \"Цифровые сервисы\" и найди опцию \"Голосование граждан России за рубежом\"."
    with dissolve

    hide mark_confused
    show mark_interested at center with dissolve
    m "И что там?"
    with dissolve

    hide erika_happy
    show erika_happy at left with dissolve
    e "Там открывается выпадающий список, где нужно выбрать страну пребывания. Система показывает список избирательных участков при дипломатических представительствах и консульствах."
    e "Можно выбрать удобный участок, увидеть адрес, часы работы и контактные данные."
    with dissolve

    hide mark_interested
    show mark_interested at center with dissolve
    m "Ничего себе! Даже в других странах заботятся о том, чтобы наши граждане могли проголосовать."
    with dissolve

    # Здесь мы можем предложить новый выбор или вернуться к началу
    jump choose_continue_or_restart


# Метка для продолжения или возврата в начало
label choose_continue_or_restart:

   
    hide mark_interested
    show erika_happy at left with dissolve
    e "Итак, теперь ты знаешь, как найти свой избирательный участок. Что дальше?"
    with dissolve

    menu:
        "Тогда идём на мой участок!":
            jump conclusion

        "А что насчет других способов поиска?":
            jump alt2

        "Давай попробуем всё заново":
            jump start # Возвращаемся к началу игры

label alt2:
    e "Тогда на помощь приходят старые добрые телефоны и личные визиты."
    show mark_interested at center with dissolve
    m "Телефон? Как это?"

    show erika_happy at left with dissolve
    e "Простой звонок. Можно позвонить в информационно-справочный центр ЦИК России. Существует бесплатный номер"
    with dissolve
    menu:
        "Кликнуть на 8 800 200 00 20":
            jump right

        "Кликнуть на 8 800 200 01 22 ":
            jump neri


label neri:
    show erika_happy at left with dissolve
    e "Нет, это телефон доверия. Правильный номер - 8 800 200 00 20"
label right:
    show erika_happy at left with dissolve
    e "Звони!"
    show mark_interested at center with dissolve
    m "И что дальше?"
    show erika_happy at left with dissolve

    e "Сообщишь оператору свой полный адрес регистрации, и он назовет тебе номер участка, адрес и даже часы работы."
    e "Очень удобно, если интернет подводит."

    show erika_happy at left with dissolve
    e "Итак, теперь ты знаешь, как найти свой избирательный участок. Что дальше?"
    with dissolve

    menu:
        "Пойдем на мой участок голосовать!":
            jump conclusion

        "Звучит надежно. А если я вообще не хочу с этим возиться онлайн, или что-то не понимаю?":
            jump alt3

        "Давай попробуем всё заново":
            jump start # Возвращаемся к началу игры
label alt3:
    hide erika_happy
    show erika_thinking at left with dissolve
    e "Тогда твой путь — личный визит в любой офис МФЦ."

    show mark_interested at center with dissolve
    m "МФЦ? Там тоже помогут?"
    hide erika_thinking
    show erika_happy at left with dissolve
    e "Конечно! Возьми с собой паспорт, чтобы тебя могли идентифицировать."
    m "А дальше?"
    e "Подойди к сотруднику, скажи, что хочешь узнать адрес своего избирательного участка. Они проверят твои данные по базе и выдадут распечатку с всей необходимой информацией."
    e "К тому же, там можно сразу уточнить график работы и как подать заявление, если вдруг захочешь проголосовать не по месту регистрации."
            # Можно добавить

# Концовка истории
label conclusion:

    
    hide erika_happy
    hide mark_interested
    show mark_confused at center with dissolve
    show erika_thinking at left with dissolve
    e "Ну вот, мы и здесь! Смотри, как всё организовано. Удобно, правда?"

    m "Невероятно. Я даже не думал, что всё будет так… цивилизованно. Спасибо, что показала мне, как это работает, Лена."
    hide mark_confused at dislove
    hide erika_thinking
    show erika_thinking at center with dissolve
    e "Интересно, за кого он проголосует?"
    hide erika_thinking
    show erika_happy with dissolve
    e "Я позову её погулять сразу после выборов и мы всё обсудим!"
    hide erika_happy
    show mark_confused at center with dissolve
    show erika_happy at left with dissolve
    m "Вот и всё. Я это сделала. Чувствую себя… частью чего-то большого."

    e "И это замечательно! Ты сегодня внесла свой вклад. И помни, что такое участие – это не разовая акция, а постоянный процесс."
    e "Найти информацию, разобраться, прийти и проголосовать – это то, что делает нас активными гражданами."

    m "Теперь я это точно понимаю. Спасибо, Лен. Это была отличная игра."

    e "Всегда пожалуйста. Главное – что ты теперь знаешь, как это сделать, и, надеюсь, будешь делать это и в будущем."

    e "Пойдём погуляем, как раз можем обсудить, как прошло голосование."

    m "С удовольствием!"
    # End of the story
    return

#