def exercise_01():
    balance = 20000
    fare = 3400
    trips = ["home-university", "university-bazaar", "bazaar-gym", "gym-home"]

    count = 0
    spent = 0
    for trip in trips:
        if balance < fare:
            print("Warning: not enough balance for " + trip + ". Stopping.")
            break
        balance -= fare
        spent += fare
        count += 1
        print(f"{trip}: -{fare}, balance {balance}")

    print(f"End of day. Trips: {count}, spent: {spent} so'm")


def exercise_02():
    scores = [78, 45, 92, 61, 38, 85, 70]
    pass_mark = 60

    passed = 0
    failed = 0
    highest = scores[0]
    total = 0

    for score in scores:
        if score >= pass_mark:
            passed += 1
        else:
            failed += 1
        if score > highest:
            highest = score
        total += score

    average = round(total / len(scores), 1)

    print(f"Passed: {passed}, Failed: {failed}")
    print(f"Highest score: {highest}")
    print(f"Average: {average}")


def exercise_03():
    products = ["tomatoes", "beef", "rice", "bread", "apples"]
    prices = [12000, 95000, 18000, 4000, 15000]

    total = 0
    max_index = 0
    for i in range(len(products)):
        print(f"{products[i]} - {prices[i]}")
        total += prices[i]
        if prices[i] > prices[max_index]:
            max_index = i

    print(f"Total: {total} so'm")
    print(f"Most expensive: {products[max_index]}")

    cheap = []
    for i in range(len(products)):
        if prices[i] < 20000:
            cheap.append(products[i])

    print("Under 20000: " + ", ".join(cheap))


def exercise_04():
    passwords = ["qwerty", "Tash2026!", "a1", "KattaQurgon99"]

    for password in passwords:
        has_digit = False
        has_upper = False
        for char in password:
            if char.isdigit():
                has_digit = True
            if char.isupper():
                has_upper = True

        if len(password) < 8:
            print(f"{password} -> WEAK (shorter than 8)")
        elif not has_digit:
            print(f"{password} -> WEAK (no digit)")
        elif not has_upper:
            print(f"{password} -> WEAK (no uppercase letter)")
        else:
            print(f"{password} -> STRONG")


def exercise_05():
    temps = [-2, 1, 4, 3, -1, 0, 5]

    warmest = 0
    coldest = 0
    below_zero = 0
    above_zero = []

    for i in range(len(temps)):
        if temps[i] > temps[warmest]:
            warmest = i
        if temps[i] < temps[coldest]:
            coldest = i
        if temps[i] < 0:
            below_zero += 1
        if temps[i] > 0:
            above_zero.append(temps[i])

    print(f"Warmest: day {warmest + 1} ({temps[warmest]}°C), Coldest: day {coldest + 1} ({temps[coldest]}°C)")
    print(f"Days below zero: {below_zero}")
    print(f"Above zero: {above_zero}")


def exercise_06():
    contacts = {"Aziz": "+998901112233", "Malika": "+998935554411"}


    def add_contact(name, number):
        contacts[name] = number
        print(f"Added: {name}")


    def find_contact(name):
        if name in contacts:
            print(f"{name}: {contacts[name]}")
        else:
            print(f"{name}: Not found")


    def show_all():
        print(f"--- All contacts ({len(contacts)}) ---")
        for name, number in contacts.items():
            print(f"{name}: {number}")


    add_contact("Dilshod", "+998977778899")
    find_contact("Malika")
    find_contact("Javlon")
    show_all()


def exercise_07():
    def convert(amount_usd, rate):
        return amount_usd * rate


    def convert_back(amount_uzs, rate):
        return amount_uzs / rate


    customers = [("Umid", 100), ("Sevara", 250), ("Botir", 40)]
    rate = 12650

    for name, amount in customers:
        print(f"{name}: {amount} USD = {convert(amount, rate)} so'm")


def exercise_08():
    words = {"olma": "apple", "kitob": "book", "quyosh": "sun", "daryo": "river"}
    answers = {"olma": "apple", "kitob": "notebook", "quyosh": "sun", "daryo": "sea"}

    score = 0
    for word, correct in words.items():
        given = answers[word]
        if given == correct:
            score += 1
            print(f"{word} -> {given} ✓")
        else:
            print(f"{word} -> {given} ✗ (correct: {correct})")

    percent = round(score / len(words) * 100)
    print(f"Score: {score}/{len(words)} ({percent}%)")


def exercise_09():
    menu = {"osh": 35000, "lagman": 32000, "somsa": 8000, "choy": 3000, "kola": 10000}
    order = {"osh": 2, "somsa": 4, "choy": 3}


    def bill(menu, order):
        subtotal = 0
        for item, quantity in order.items():
            if item not in menu:
                print(f"Sorry, {item} is not on our menu.")
                continue
            line = menu[item] * quantity
            subtotal += line
            print(f"{item} x{quantity} = {line}")
        service = round(subtotal * 0.1)
        total = subtotal + service
        print(f"Subtotal: {subtotal}")
        print(f"Service 10%: {service}")
        print(f"TOTAL: {total} so'm")


    bill(menu, order)


def exercise_10():
    attendance = {
        "Aziza": [1, 1, 0, 1, 1],
        "Bekzod": [1, 0, 0, 1, 0],
        "Kamola": [1, 1, 1, 1, 1],
    }

    perfect = []
    for name, lessons in attendance.items():
        present = 0
        for value in lessons:
            present += value
        percent = round(present / len(lessons) * 100)
        line = f"{name}: {percent}%"
        if percent < 80:
            line += " WARNING"
        print(line)
        if present == len(lessons):
            perfect.append(name)

    print("Perfect attendance: " + ", ".join(perfect))


def exercise_11():
    def analyze(text):
        words = text.lower().split()
        longest = words[0]
        counts = {}
        for word in words:
            if len(word) > len(longest):
                longest = word
            if word in counts:
                counts[word] += 1
            else:
                counts[word] = 1
        print(f"Words: {len(words)}")
        print(f"Longest word: {longest}")
        print(f"Counts: {counts}")


    analyze("Bu yil qish sovuq keldi lekin bu yil qor kam")


def exercise_12():
    def fare(km, minutes, is_night):
        price = 5000 + 2000 * km + 300 * minutes
        if is_night:
            price = price * 1.5
        return int(price / 100 + 0.5) * 100


    rides = [(7, 18, False), (12, 25, True), (3, 9, False)]

    for number, (km, minutes, is_night) in enumerate(rides, start=1):
        period = "night" if is_night else "day"
        print(f"Ride {number}: {km} km, {minutes} min, {period} -> {fare(km, minutes, is_night)} so'm")


def exercise_13():
    results = [
        ("Paxtakor", "Navbahor", 2, 1),
        ("Bunyodkor", "Paxtakor", 0, 0),
        ("Navbahor", "Bunyodkor", 3, 2),
    ]

    points = {}
    for home, away, home_goals, away_goals in results:
        if home not in points:
            points[home] = 0
        if away not in points:
            points[away] = 0
        if home_goals > away_goals:
            points[home] += 3
        elif home_goals < away_goals:
            points[away] += 3
        else:
            points[home] += 1
            points[away] += 1

    table = sorted(points.items(), key=lambda item: item[1], reverse=True)

    for position, (team, pts) in enumerate(table, start=1):
        label = "pt" if pts == 1 else "pts"
        print(f"{position}. {team} - {pts} {label}")


def exercise_14():
    questions = [
        {"q": "Capital of Uzbekistan?", "options": ["Samarkand", "Tashkent", "Bukhara"], "correct": 1},
        {"q": "2 + 2 * 2 = ?", "options": ["4", "6", "8"], "correct": 1},
        {"q": "Largest planet?", "options": ["Mars", "Jupiter", "Earth"], "correct": 1},
        {"q": "Year Amir Temur was born?", "options": ["1336", "1405", "1500"], "correct": 0},
    ]

    answers = [1, 2, 1, 0]


    def play(questions, answers):
        score = 0
        for i, question in enumerate(questions):
            chosen = question["options"][answers[i]]
            correct = question["options"][question["correct"]]
            if answers[i] == question["correct"]:
                score += 1
                print(f"Q{i + 1}: {question['q']} -> {chosen} ✓")
            else:
                print(f"Q{i + 1}: {question['q']} -> {chosen} ✗ (correct: {correct})")

        percent = round(score / len(questions) * 100)
        if percent == 100:
            verdict = "Champion!"
        elif percent >= 50:
            verdict = "Not bad"
        else:
            verdict = "Read more books"
        print(f"Result: {score}/{len(questions)} ({percent}%) - {verdict}")


    play(questions, answers)


def exercise_15():
    stock = {
        "cola": {"price": 10000, "qty": 24},
        "pepsi": {"price": 9500, "qty": 0},
        "suv": {"price": 2000, "qty": 150},
    }


    def sell(name, qty):
        if name not in stock:
            print(f"{name} is not in the shop")
            return
        if stock[name]["qty"] < qty:
            print(f"Cannot sell {qty} {name} - only {stock[name]['qty']} left")
            return
        stock[name]["qty"] -= qty
        print(f"Sold {qty} {name}")


    def restock(name, qty):
        if name not in stock:
            print(f"{name} is not in the shop")
            return
        stock[name]["qty"] += qty
        print(f"Restocked {name} +{qty}")


    def report():
        print("--- INVENTORY ---")
        total = 0
        for name, info in stock.items():
            value = info["price"] * info["qty"]
            total += value
            line = f"{name}: {info['qty']} pcs x {info['price']} = {value}"
            if info["qty"] == 0:
                line += " OUT OF STOCK"
            print(line)
        print(f"Total value: {total} so'm")


    sell("cola", 2)
    sell("pepsi", 5)
    restock("pepsi", 12)
    report()


if __name__ == "__main__":
    exercise_01()
    print()
    exercise_02()
    print()
    exercise_03()
    print()
    exercise_04()
    print()
    exercise_05()
    print()
    exercise_06()
    print()
    exercise_07()
    print()
    exercise_08()
    print()
    exercise_09()
    print()
    exercise_10()
    print()
    exercise_11()
    print()
    exercise_12()
    print()
    exercise_13()
    print()
    exercise_14()
    print()
    exercise_15()
