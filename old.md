* Just saved this from my new scirpt in case I want to go back to using go
  after the 2026 year
```bash
main_file="$day_dir/main.go"

[ ! -f "$main_file" ] && cat > "$main_file" <<- EOM
package main

import (
 "flag"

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
}
 EOM
```
