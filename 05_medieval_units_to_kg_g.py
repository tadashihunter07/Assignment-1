talents = float(input("Enter talents: "))
pounds = float(input("Enter pounds: "))
lots = float(input("Enter lots: "))

# conversions
# 1 talent = 20 pounds
# 1 pound = 32 lots
# 1 lot = 13.3 grams
total_lots = talents * 20 * 32 + pounds * 32 + lots
total_grams = total_lots * 13.3

kilograms = int(total_grams // 1000)
grams = total_grams - kilograms * 1000

print("The weight in modern units:")
print(f"{kilograms} kilograms and {grams} grams.")
