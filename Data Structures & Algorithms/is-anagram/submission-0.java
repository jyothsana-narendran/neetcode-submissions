class Solution {
    public boolean isAnagram(String s, String t) {
        int[] seen = new int[26];
        char[] s1 = s.toCharArray();
        char[] s2 = t.toCharArray();
        for (int i = 0; i < s.length(); i++){
            seen[s1[i] - 'a'] = seen[s1[i] - 'a'] + 1;
        }
        for (int j = 0; j < t.length(); j++){
            seen[s2[j] - 'a'] = seen[s2[j] - 'a'] - 1;
        }
        for (int k = 0; k < 26; k++){
            if (seen[k] != 0){
                return false;
            }
        }
        return true;

    }
}
