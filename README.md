# Технологии программирования · практические работы 1–6

Serghei Tolmaciov · TI-265 · вариант 3 · порядковый номер в группе 3.

Работы 1–3 выполняют общие упражнения методичек. В работах 4 и 5 выбран вариант «Контактная книга», в работе 6 — «Система бронирования авиарейсов». В каждой папке находится самостоятельная программа. Все текстовые файлы имеют кодировку UTF-8.

| № | Тема и пояснения | Проверка в терминале | Комплект для ELSE |
|---|---|---|---|
| 1 | [Первые программы](Lab_01/report_notes.md) | 4 из 4, средние и повторный ввод | main.py, report_notes.md, input.txt, sample_output.txt |
| 2 | [Циклы и уравнения](Lab_02/report_notes.md) | 11 из 11, включая вырожденные уравнения | main.py, report_notes.md с блок-схемами, input.txt, sample_output.txt |
| 3 | [Функции и рекурсия](Lab_03/report_notes.md) | 5 из 5, включая кубик, время и глубину рекурсии | main.py, report_notes.md, input.txt, sample_output.txt |
| 4 | [Контактная книга](Lab_04/report_notes.md) | 7 из 7, проверены порядок, поиск и содержимое экспортов | main.py, agenda.json, agenda_curata.csv, agenda_domenii.json, report_notes.md |
| 5 | [Модули и журналирование](Lab_05/report_notes.md) | 10 из 10, проверены исключения, уровни и сохранение журнала | main.py, contacts.py, agenda.json, agenda_curata.csv, agenda_domenii.json, app.log, report_notes.md |
| 6 | [Бронирование авиарейсов](Lab_06/report_notes.md) | 6 из 6, проверены места, отмены, паспорт и счётчик | main.py, report_notes.md, input.txt, sample_output.txt |

## Запуск

1. Откройте корневую папку в VS Code. Выберите терминал PowerShell.
2. Перейдите в каталог нужной работы, например `cd Lab_04`.
3. Выполните `& D:\python.exe -X utf8 .\main.py`. На другом ПК с установленным Python можно использовать `python -X utf8 main.py`.
4. Для № 4 и 5 держите agenda.json в текущем каталоге. Для поиска по домену добавьте аргумент `--domain org.com`. В № 1–3 и 6 готовые примеры ввода и консольный вывод лежат рядом с программой.

Проверка выполнена на Windows под Python 3.13.2 через обычный запуск каждого main.py. Установленное расширение VS Code — ms-python.python. Для IDLE на этом ПК доступна пользовательская установка Python 3.14.0 с Tk 8.6. Внешних библиотек для работ нет.

[Ведомость курса ELSE](https://else.fcim.utm.md/grade/report/user/index.php?id=25220)
