def read_money(message, positive=False):
    while True:
        try:
            value = input(message).replace(",", ".").strip()

            parts = value.split(".")

            if len(parts) > 2 or not parts[0].isdigit():
                raise ValueError

            if len(parts) == 2:
                if not parts[1].isdigit() or len(parts[1]) > 2:
                    raise ValueError
                cents = int(parts[1].ljust(2, "0"))
            else:
                cents = 0

            amount = int(parts[0]) * 100 + cents

            if positive and amount == 0:
                raise ValueError

            return amount

        except ValueError:
            print("Введите неотрицательное число (до 2 знаков после запятой)")


def money(value):
    return f"{value // 100}.{value % 100:02d}"


def round_half_up(value, divider):
    if value >= 0:
        return (value + divider // 2) // divider
    return -((-value + divider // 2) // divider)

while True:
    print("\n=== КАЛЬКУЛЯТОР ===")
    purchase_price = read_money("Закупочная цена за штуку без НДС (€): ")
    quantity = 0

    while quantity < 1:
        try:
            quantity = int(input("Количество штук: "))
            if quantity < 1:
                print("Количество должно быть не меньше 1.")
        except ValueError:
            print("Введите целое число.")

    additional_costs = read_money("Дополнительные расходы (€): ")
    offer_price = read_money("Цена предложения без НДС (€): ", True)
    vat_rate = read_money("Ставка НДС (%): ")

# Расчёты
    total_cost = purchase_price * quantity + additional_costs

    client_price = round_half_up(
        offer_price * (10000 + vat_rate), 10000
    )

    profit = offer_price - total_cost

    margin = round_half_up(profit * 1000, offer_price)

# Результаты
    print("\n=== РЕЗУЛЬТАТЫ ===")

    print("Себестоимость:", money(total_cost), "€")
    print("Итог для клиента:", money(client_price), "€")
    print("Прибыль:", money(profit), "€")

    sign = "-" if margin < 0 else ""
    margin = abs(margin)

    print("Маржа:", sign + str(margin // 10) + "." + str(margin % 10), "%")

    if profit < 0:
        print("ЗАКАЗ УБЫТОЧНЫЙ!")
    elif profit == 0:
        print("Заказ не приносит прибыли.")
    else:
        print("Заказ прибыльный.")

    #retry = input("\nСделать новый расчёт? ("нет" чтобы ): ").lower()
    retry = input('\nСделать новый расчёт? ("нет" чтобы выйти): ').lower()

#if retry = "да":
    #if retry != "да":
    if retry == "нет":
        break
