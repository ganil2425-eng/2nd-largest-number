{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": [],
      "authorship_tag": "ABX9TyP9pPXl38TzdsNWECHuzhjr",
      "include_colab_link": true
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "view-in-github",
        "colab_type": "text"
      },
      "source": [
        "<a href=\"https://colab.research.google.com/github/ganil2425-eng/2nd-largest-number/blob/main/Python_Calculator_Menu.py\" target=\"_parent\"><img src=\"https://colab.research.google.com/assets/colab-badge.svg\" alt=\"Open In Colab\"/></a>"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "id": "7I6beqAZGLIC"
      },
      "outputs": [],
      "source": [
        "def square(x):\n",
        "    return x*x\n",
        "\n",
        "def cube(x):\n",
        "    return x**3\n",
        "\n",
        "def power(x, y):\n",
        "    return x**y\n",
        "\n",
        "\n",
        "def is_even(x):\n",
        "\n",
        "    if x%2 == 0:\n",
        "        return \"Even\"\n",
        "    else:\n",
        "        return \"Odd\"\n",
        "\n",
        "while True:\n",
        "\n",
        "    print('''====MENU====\\n1.Square\\n2.Cube\\n3.Power\\n4.Even/Odd\\n5.Exit''')\n",
        "\n",
        "    try:\n",
        "        choose = int(input(\"Choose: \"))\n",
        "    except ValueError:\n",
        "        print(\"Please enter a number!\")\n",
        "        continue\n",
        "\n",
        "    if choose == 1:\n",
        "\n",
        "        try:\n",
        "            num = int(input(\"Enter number: \"))\n",
        "            print(f\"Square is = {square(num)}\")\n",
        "        except ValueError:\n",
        "            print(\"Please enter a number!\")\n",
        "            continue\n",
        "\n",
        "    elif choose == 2:\n",
        "\n",
        "        try:\n",
        "            num = int(input(\"Enter your number: \"))\n",
        "            print(f\"Cube is = {cube(num)}\")\n",
        "        except ValueError:\n",
        "            print(\"Please enter a number!\")\n",
        "            continue\n",
        "\n",
        "    elif choose == 3:\n",
        "\n",
        "        try:\n",
        "            num = int(input(\"Enter number: \"))\n",
        "            pvr = int(input(\"Enter power: \"))\n",
        "            print(f\"Power result = {power(num, pvr)}\")\n",
        "        except ValueError:\n",
        "            print(\"Please enter a number!\")\n",
        "            continue\n",
        "\n",
        "    elif choose == 4:\n",
        "\n",
        "        try:\n",
        "            num = int(input(\"Enter number: \"))\n",
        "            print(is_even(num))\n",
        "        except ValueError:\n",
        "            print(\"Please enter a number!\")\n",
        "            continue\n",
        "\n",
        "    elif choose == 5:\n",
        "        print(\"Exit Successfuly\")\n",
        "        break\n",
        "\n",
        "    else:\n",
        "        print(\"Enter valid number\")\n",
        "\n",
        "\n"
      ]
    }
  ]
}