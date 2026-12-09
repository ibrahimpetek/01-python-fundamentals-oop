# Logical Operators

age = 20
has_ticket = True
is_banned = False

# and: tüm koşulların True olması gerekir
can_enter = (age >= 18) and has_ticket and (not is_banned)
print("Giriş yapabilir mi?:", can_enter)  # True

# or: en az bir koşulun True olması yeterlidir
has_discount = (age < 18) or (age >= 65) or has_ticket
print("İndirim/geçiş hakkı:", has_discount)  # True

# not: boolean sonucu tersine çevirir
print("Engelli değil mi?:", not is_banned)  # True