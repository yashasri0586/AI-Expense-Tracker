import backend


def chatbot_response(message, username):

    message = message.lower().strip()

    budget = backend.get_budget(username)
    expense = backend.total_expense(username)
    remaining = budget - expense

    category_data = backend.category_expense_summary(username)

    if category_data:
        highest_category = max(category_data, key=category_data.get)
        highest_amount = category_data[highest_category]
        total = sum(category_data.values())
        percentage = (highest_amount / total) * 100
    else:
        highest_category = None
        highest_amount = 0
        percentage = 0

    # -------------------- Greeting --------------------
    if any(word in message for word in ["hi", "hello", "hey"]):
        return (
            f"👋 Hello {username}!\n\n"
            "I'm your Smart Finance Assistant.\n"
            "I'm here to help you understand your spending, budget, and financial habits."
        )

    # -------------------- Remaining Budget --------------------
    elif any(word in message for word in [
        "remaining",
        "balance",
        "budget left",
        "money left"
    ]):
        return (
            f"💰 Monthly Budget : ₹{budget:.2f}\n\n"
            f"💸 Total Expenses : ₹{expense:.2f}\n\n"
            f"✅ Remaining Budget : ₹{remaining:.2f}"
        )

    # -------------------- Budget --------------------
    elif "budget" in message:

        if expense > budget:

            exceeded = expense - budget

            return (
                f"💰 Your monthly budget is ₹{budget:.2f}.\n\n"
                f"You've spent ₹{expense:.2f} so far.\n\n"
                f"🔴 You've exceeded your budget by ₹{exceeded:.2f}.\n\n"
                "Consider reducing non-essential expenses next month."
            )

        else:

            return (
                f"💰 Your monthly budget is ₹{budget:.2f}.\n\n"
                f"You've spent ₹{expense:.2f} so far.\n\n"
                f"✅ You still have ₹{remaining:.2f} remaining."
            )

    # -------------------- Expenses --------------------
    elif any(word in message for word in [
        "expense",
        "expenses",
        "spending"
    ]):
        return (
            f"💸 Your total recorded expenses are ₹{expense:.2f}."
        )

    # -------------------- Unable to Save --------------------
    elif any(text in message for text in [
        "unable to save",
        "can't save",
        "cannot save",
        "not saving"
    ]):

        if highest_category:

            return (
                f"💙 I understand that saving money isn't always easy.\n\n"
                f"So far, you've spent ₹{expense:.2f} from your monthly budget.\n\n"
                f"Your highest spending category is **{highest_category}**, "
                f"where you've spent **₹{highest_amount:.2f}** "
                f"({percentage:.1f}% of your total expenses).\n\n"
                f"Reducing your **{highest_category}** expenses gradually can make saving much easier.\n\n"
                "Small and consistent changes often create the biggest financial improvements."
            )

        else:

            return (
                "💙 Start tracking your expenses regularly.\n\n"
                "Once you build a spending history, I'll be able to give personalized suggestions."
            )

    # -------------------- Saving Tips --------------------
    elif any(text in message for text in [
        "save money",
        "saving tips",
        "how can i save",
        "tips"
    ]):

        if highest_category:

            return (
                f"💡 Based on your spending pattern:\n\n"
                f"• Total Expenses : ₹{expense:.2f}\n"
                f"• Highest Spending Category : {highest_category}\n"
                f"• Amount Spent : ₹{highest_amount:.2f}\n"
                f"• Expense Share : {percentage:.1f}%\n\n"
                f"Reducing your **{highest_category}** expenses by even 10–15% can improve your monthly savings.\n\n"
                "Remember, consistent financial habits lead to long-term success."
            )

        else:

            return (
                "💡 Start recording your daily expenses first.\n\n"
                "I'll then analyze your spending and provide personalized saving suggestions."
            )

    # -------------------- Overspending --------------------
    elif any(text in message for text in [
        "overspent",
        "spent too much",
        "too much"
    ]):

        if expense > budget:

            return (
                f"🔴 According to your records, you've exceeded your monthly budget.\n\n"
                f"Budget : ₹{budget:.2f}\n"
                f"Expenses : ₹{expense:.2f}\n\n"
                f"Your highest spending category is **{highest_category}**, "
                f"where you've spent **₹{highest_amount:.2f}**.\n\n"
                "Try reducing this category next month to stay within your budget."
            )

        else:

            return (
                "🟢 Good news! You're still within your budget.\n\n"
                "Keep tracking your expenses and continue spending wisely."
            )

    # -------------------- Financial Advice --------------------
    elif any(text in message for text in [
        "financial advice",
        "advice",
        "improve my finances"
    ]):

        return (
            "📈 Good financial habits are built step by step.\n\n"
            "• Follow your monthly budget.\n"
            "• Track every expense.\n"
            "• Save consistently.\n"
            "• Avoid unnecessary spending.\n"
            "• Review your expenses regularly."
        )

    # -------------------- Motivation --------------------
    elif any(text in message for text in [
        "motivate me",
        "motivation",
        "encourage me"
    ]):

        return (
            "🌟 Every small saving today creates a better financial future.\n\n"
            "Don't aim for perfection.\n"
            "Aim for consistency.\n\n"
            "Every smart financial decision you make today will benefit you tomorrow."
        )

    # -------------------- Default --------------------
    else:

        return (
            "🤖 I'm your Smart Finance Assistant.\n\n"
            "I can help you with:\n\n"
            "💰 Budget\n"
            "💸 Expenses\n"
            "💡 Saving Money\n"
            "📊 Spending Analysis\n"
            "📈 Financial Advice\n"
            "🌟 Motivation\n\n"
            "Ask me any finance-related question!"
        )