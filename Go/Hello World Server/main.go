package main

import (
	"fmt"
	"net/http"
)

func main() {
	http.HandleFunc("/", func(w http.ResponseWriter, r *http.Request) {
		n, err := fmt.Fprintf(w, "Hello World")
		if err != nil {
			fmt.Println("Error while formatting response: ", err)
		}
		fmt.Printf("%v bytes were send to user\n", n)
	})

	http.ListenAndServe(":4400", nil)
}
