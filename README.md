# Правила sing-box

В direct.list добавляют прямые доменные исключения, в vpn.list — приоритетные правила VPN.
Формат строки — DOMAIN-SUFFIX,example.org либо DOMAIN,host.example.org.
Общие российские домены берутся из публичного [агрегата](https://github.com/Jeliren/shadowrocket-russia-direct/blob/main/direct-curated.list) без изменения исходного репозитория.

GitHub Actions проверяет правила при отправке изменений и ежедневно.
После успешной сборки main автоматически обновляется ветка published.
При ошибке остаётся предыдущая публикация. Для проверки локально выполните `python3 build.py`.

Публичные наборы для маршрутизации и DNS в формате sing-box source

- [manual.json](https://raw.githubusercontent.com/Jeliren/sing-box-rules/published/manual.json)
- [domestic.json](https://raw.githubusercontent.com/Jeliren/sing-box-rules/published/domestic.json)
- [force.json](https://raw.githubusercontent.com/Jeliren/sing-box-rules/published/force.json)

Здесь хранятся только публичные правила и код сборки. Не добавляйте сюда клиентские конфигурации и данные подключения.
