from shapes.___init__ import Circle, Rectangle, Triangle
from utils import get_valid_index, get_valid_float

shapes_db = []


def main():
    while True:
        print("")
        print('--- SHAPES MANAGER V3.0 ---')
        print('1. Add new shape')
        print('2. List all shapes')
        print('3. Show shape details')
        print('4. Remove shape')
        print('5. Show sum of all areas')
        print('6. Show sum of all perimeters')
        print('7. Exit\n')

        try:
            choice = int(input("Choose an option: ").strip())
        except ValueError:
            print("Invalid option. Try again.")
            continue

        if choice == 7:
            print("Goodbye!")
            break
        elif choice == 1:
            print('')
            print('Types:')
            print('1. Circle')
            print('2. Rectangle')
            print('3. Triangle')

            choice_shape = get_valid_index("Select type: ", 3)
            choice_color = input("Enter color: ").strip()

            if choice_shape == 0:
                choice_radius = get_valid_float("Enter radius: ")
                try:
                    circle = Circle(choice_color, choice_radius)
                    shapes_db.append(circle)
                    print("Success: Shape added!")
                except ValueError as e:
                    print(e)
            elif choice_shape == 1:
                choice_width = get_valid_float("Enter width: ")
                choice_height = get_valid_float("Enter height: ")
                try:
                    rectangle = Rectangle(choice_color, choice_width, choice_height)
                    shapes_db.append(rectangle)
                    print("Success: Shape added!")
                except ValueError as e:
                    print(e)

            elif choice_shape == 2:
                choice_a = get_valid_float("Side A: ")
                choice_b = get_valid_float("Side B: ")
                choice_c = get_valid_float("Side C: ")
                try:
                    triangle = Triangle(choice_color, choice_a, choice_b, choice_c)
                    shapes_db.append(triangle)
                    print("Success: Shape added!")
                except ValueError as e:
                    print(e)
        elif choice == 2:
            if not shapes_db:
                print("List is empty.")
            else:
                for i, shape in enumerate(shapes_db, 1):
                    print(f"{i}. {shape}")
        elif choice == 3:
            if not shapes_db:
                print("List is empty.")
            else:
                print("--- SHAPE DETAILS ---")
                idx = get_valid_index("Enter shape number: ", len(shapes_db))
                shape = shapes_db[idx]
                area = shape.get_area()
                perimeter = shape.get_perimeter()
                print('------------------------------')
                print(f'Info : {shape}')
                print(f'Area : {area:.2f}')
                print(f'Perimeter : {perimeter:.2f}')
                print('------------------------------')
        elif choice == 4:
            if not shapes_db:
                print("List is empty.")
            else:
                print("--- SHAPE DETAILS ---")
                idx = get_valid_index("Enter shape number: ", len(shapes_db))
                removed = shapes_db.pop(idx)
                print(f'Success: Removed {removed}')
        elif choice == 5:
            if not shapes_db:
                print("List is empty.")
            else:
                total = sum(s.get_area() for s in shapes_db)
                print(f'Total Area of {len(shapes_db)} shapes: {total:.2f}')
        elif choice == 6:
            if not shapes_db:
                print("List is empty.")
            else:
                total = sum(s.get_perimeter() for s in shapes_db)
                print(f'Total Perimeter of {len(shapes_db)} shapes: {total:.2f}')
        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
