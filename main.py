def ciruit(A, B, C):
    output_one = A & B
    output_two = B | C
    output_three = output_two & C
    output_four = output_two & output_three
    final_output = (output_one, output_two, output_three, output_four)
    print(final_output)