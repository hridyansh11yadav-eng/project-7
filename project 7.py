start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))

squares = []
even_squares = []
odd_squares = []

for num in range(start, end + 1):
    sq = num * num
    squares.append(sq)

for value in squares:
    if value % 2 == 0:
        even_squares.append(value)
    else:
        odd_squares.append(value)

print("Square values:", squares)
print("Even squares:", even_squares)
print("Odd squares:", odd_squares)
