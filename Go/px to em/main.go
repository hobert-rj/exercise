package main

func main() {
	// reader := bufio.NewReader(os.Stdin)
	// unnecessaryWhiteSpaces := regexp.MustCompile(`^[\s\p{Zs}]+|[\s\p{Zs}]+$`)
	// fmt.Println(`/* Type "End" to end the program */`)
	// for {
	// fmt.Println("Enter path of folder you want to process:")
	// inp, err := reader.ReadString('\n')
	// if err != nil {
	// 	fmt.Println("err:\n", err)
	// }
	// inp = unnecessaryWhiteSpaces.ReplaceAllString(inp, "")
	// if strings.ToLower(inp) == "end" {
	// 	break
	// }
	Accepted_Formats := []string{".html", ".scss"}
	inp := `E:\Programming\Angular\AngularPractice (+ Ionic)\src`
	dir := ReadDir(inp)
	dir.ProcessFolder(*Accepted_Formats)
	// }
}
