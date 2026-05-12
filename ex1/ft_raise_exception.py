#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_raise_exception.py                                :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: rarabeto <rarabeto@student.42.fr>            +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/12 11:08:30 by rarabeto            #+#    #+#            #
#   Updated: 2026/05/12 11:38:38 by rarabeto           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def input_temperature(temp_str: str) -> int:
    temp_int = int(temp_str)
    if (temp_int < 0):
        raise ValueError(f"{temp_int}°C is too cold for plants (max 40°C)")
    if (temp_int > 40):
        raise ValueError(f"{temp_int}°C is too hot for plants (max 40°C)")
    return (temp_int)


def test_temperature() -> None:
    temperature = ["25", "abc", "100", "-50"]
    for value in temperature:
        try:
            input_temperature(value)
            print(f"input data is '{value}'")
            print(f"Temperature is now {value}°C\n")
        except ValueError as err:
            print(f"input data is '{value}'")
            print(f"Caught input_temperature errror: {err}\n")


if __name__ == "__main__":
    print("=== Garden Temperature ===")
    test_temperature()
    print("All tests completed - program didn't crash")
