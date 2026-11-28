import java.util.Scanner;

public class SwitchProgram {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter a number: ");
        int n = sc.nextInt();

        int sum = 0;

        switch (n) {
            case 5:
                sum = 1 + 2 + 3 + 4 + 5;
                break;
            case 10:
                sum = 1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 9 + 10;
                break;
            default:
                System.out.println("No calculation available");
        }

        System.out.println("Total sum = " + sum);
        
        sc.close(); // Closes the Scanner
    }
}