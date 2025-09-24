public class AutoKeyEncrypt {
    private static final String ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
 
    public static String autoEncryption(String msg, String key) {
        msg = msg.toUpperCase();
        key = key.toUpperCase();
        String newKey = (key + msg).substring(0, msg.length());
        StringBuilder encryptMsg = new StringBuilder();
        for (int i = 0; i < msg.length(); i++) {
            int a = ALPHABET.indexOf(msg.charAt(i));
            int b = ALPHABET.indexOf(newKey.charAt(i));
            encryptMsg.append(ALPHABET.charAt((a + b) % 26));
        }
        return encryptMsg.toString();
    }
    public static void main(String[] args) {
        String msg = "HELLO";
        String key = "N";
        String enc = autoEncryption(msg, key);
        System.out.println("Plaintext: " + msg);
        System.out.println("Encrypted: " + enc);
    }
}
