# Mijozlarga xizmat ko'rsatish sifatini nazorat qilish tizimi


# 1-funksiya: ticketlarning umumiy qiymatini hisoblaydi
def calculate_tickets_value(ticket_type, tickets_resolved, priority_level):
    if ticket_type == "technical":
        if priority_level == "low":
            price = 20
        elif priority_level == "medium":
            price = 35
        else:
            price = 55
    elif ticket_type == "billing":
        if priority_level == "low":
            price = 15
        elif priority_level == "medium":
            price = 25
        else:
            price = 40
    else:  # general
        if priority_level == "low":
            price = 10
        elif priority_level == "medium":
            price = 18
        else:
            price = 28

    total = price * tickets_resolved
    return total


# 2-funksiya: samaradorlik foizini hisoblaydi
def calculate_resolution_efficiency(agent_quarters, baseline_tickets, resolved_tickets):
    expected_tickets = 1000 + (agent_quarters * 100)
    ticket_capacity = expected_tickets - baseline_tickets
    efficiency = (resolved_tickets - baseline_tickets) / ticket_capacity * 100
    return efficiency


# 3-funksiya: samaradorlikka qarab daraja beradi
def determine_performance_level(efficiency_percent):
    if efficiency_percent < 50:
        return "Developing Level"
    elif efficiency_percent < 60:
        return "Competent Level"
    elif efficiency_percent < 70:
        return "Proficient Level"
    elif efficiency_percent <= 85:
        return "Advanced Level"
    else:
        return "Expert Level"


# 4-funksiya: bonusni hisoblaydi
def calculate_performance_bonus(value, tickets, level_multiplier):
    base_bonus = value * 0.05 + tickets * 2
    final_bonus = base_bonus * level_multiplier
    return round(final_bonus, 1)


# 5-funksiya: qo'shimcha o'qitish kerakmi?
def needs_additional_training(service_weeks, total_tickets, avg_efficiency):
    if service_weeks >= 6 and avg_efficiency < 50:
        return True
    if total_tickets < 100 and avg_efficiency < 60:
        return True
    if service_weeks >= 4 and avg_efficiency < 40:
        return True
    return False


# 6-funksiya: hisobotni chiqaradi
def generate_quality_report(agent_name, ticket_type, tickets, priority_level,
                            agent_quarters, baseline_tickets, resolved_tickets,
                            service_weeks):
    # Hamma hisob-kitoblarni qilamiz
    value = calculate_tickets_value(ticket_type, tickets, priority_level)
    efficiency = calculate_resolution_efficiency(agent_quarters, baseline_tickets, resolved_tickets)
    level = determine_performance_level(efficiency)

    # Darajaga qarab multiplier tanlaymiz
    if level == "Developing Level":
        multiplier = 0.5
    elif level == "Competent Level":
        multiplier = 1.0
    elif level == "Proficient Level":
        multiplier = 1.2
    elif level == "Advanced Level":
        multiplier = 1.5
    else:
        multiplier = 1.8

    bonus = calculate_performance_bonus(value, tickets, multiplier)
    training = needs_additional_training(service_weeks, tickets, efficiency)

    if training:
        training_text = "Yes"
    else:
        training_text = "No"

    # Chiqarish
    print("Quality Report for:", agent_name)
    print("-" * 40)
    print("Ticket Type:", ticket_type)
    print("Tickets Resolved:", tickets)
    print("Priority Level:", priority_level)
    print("Tickets Value: $" + str(value))
    print("Efficiency Analysis:")
    print("  Experience: " + str(agent_quarters) + " quarters, Baseline: " + str(baseline_tickets)
          + ", Resolved Tickets: " + str(resolved_tickets))
    print("  Efficiency: " + str(round(efficiency, 1)) + "%")
    print("  Performance Level:", level)
    print("Performance Bonus: $" + str(bonus))
    print("Service Weeks:", service_weeks)
    print("Additional Training Needed:", training_text)


# Dastur shu yerdan boshlanadi
print("CUSTOMER SERVICE QUALITY MONITOR")
print("=" * 40)

generate_quality_report("Harper", "technical", 45, "high", 3, 800, 1150, 3)
print()
print("=" * 40)

generate_quality_report("Indigo", "billing", 60, "medium", 5, 900, 1300, 5)
print()
print("=" * 40)

generate_quality_report("Jesse", "general", 30, "low", 8, 850, 950, 7)
