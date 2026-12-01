package main

import (
	"flag"
	"fmt"
	"math/big"
	// "strconv"
	"strings"

	"github.com/skykosiner/AOC/pkg/utils"
)

func main() {
	test := flag.Bool("test", false, "Run test case or not")
	flag.Parse()

	var inputFile string
	if *test {
		inputFile = "./input.test"
	} else {
		inputFile = "./input"
	}

	lines := utils.ReadFile(inputFile)
	var grid [][]string
	for _, line := range lines {
		var row []string
		items := strings.Fields(line)
		for _, item := range items {
			row = append(row, item)
		}

		grid = append(grid, row)
	}

	var sums []*big.Int
	for x := range grid {
		sum := big.NewInt(1)
		var nums []*big.Int
		var plus bool

		column := readColumn(grid, x)

		for _, item := range column {
			n, success := new(big.Int).SetString(item, 10)
			if !success {
				if item == "+" {
					plus = true
				} else {
					plus = false
				}
				break
			}

			nums = append(nums, n)
		}

		for _, num := range nums {
			if plus {
				if sum.Cmp(big.NewInt(1)) == 0 {
					sum = big.NewInt(0)
				}

				sum.Add(sum, num)
			} else {
				sum.Mul(sum, num)
			}
		}

		sums = append(sums, sum)
	}

	fmt.Println(sums)

	total := big.NewInt(0)
	for _, sum := range sums {
		total.Add(total, sum)
	}

	fmt.Println(total)
}
