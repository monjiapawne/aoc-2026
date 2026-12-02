package main

import (
	"cmp"
	"fmt"
	"maps"
	"os"
	"path/filepath"
	"runtime"
	"slices"
	"strconv"
	"strings"
)

func main() {
	_, file, _, _ := runtime.Caller(0)
	data, _ := os.ReadFile(filepath.Join(filepath.Dir(file), "input.txt"))
	lines := strings.Split(strings.TrimSpace(string(data)), "\n")

	sortedLines := countAndSort(lines)
	fmt.Println(one(sortedLines))
	fmt.Println(two(sortedLines))
}

func one(ids []string) int {
	total := 1
	for _, id := range ids[:3] {
		val, _ := strconv.Atoi(id)
		total *= val
	}
	return total
}

func two(ids []string) int {
	total := 1
	for _, id := range ids[len(ids)-3:] {
		val, _ := strconv.Atoi(id)
		total *= val
	}
	return total
}

func countAndSort(s []string) []string {
	counter := make(map[string]int)
	for _, id := range s {
		counter[id]++
	}

	sortedKeys := slices.SortedFunc(
		maps.Keys(counter),
		func(a, b string) int {
			return cmp.Compare(counter[b], counter[a])
		})

	return sortedKeys
}
