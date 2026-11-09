import java.util.Scanner;
public class Win {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int k = sc.nextInt();
        sc.nextLine();
        String w = sc.nextLine();
        int [] a = new int[n + 1];
        for(int i = 1; i <= n; i++) {
            char p = w.charAt(i-1);
            if(p == 'W') {
                a[i] = 1;
            } else {
                a[i] = -1;
            }
        }
 
        for(int i = 1; i <= n; i++) {
            a[i] += a[i-1];
        }
        for(int i = 0; i < k; i++) {
            int l = sc.nextInt();
            int r = sc.nextInt();
            int total = a[r] - a[l - 1];
            if(total > 0) {
                System.out.print("Y");
            } else {
                System.out.print("N");
            }
        }
    }
}