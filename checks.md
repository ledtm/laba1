Початковий стан у всіх перевірках: `status = new`, `technician_id = None`, майстер `id = 7`.
## Критерії приймання
| AC | Вхід | Очікуваний результат | Фактичний результат | Статус |
|---|---|---|---|---|
| AC-01 | active=true, prep=10, travel=20, deadline=30 | (True, None); technician_id=7, status=in_progress | (True, None); technician_id=7, status=in_progress | PASS |
| AC-02 | active=true, prep=10, travel=21, deadline=30 | (False, "no_time"); заявка без змін | (False, "no_time"); status=new, technician_id=None | PASS |
| AC-03 | active=false, prep=10, travel=15, deadline=30 | (False, "inactive"); заявка без змін | (False, "inactive"); status=new, technician_id=None | PASS |
