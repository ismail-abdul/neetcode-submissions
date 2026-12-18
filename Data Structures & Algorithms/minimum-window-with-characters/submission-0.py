class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""
        window_count = [0 for _ in range(122)]
        t_count = deepcopy(window_count)
        for char in t:
            t_count[ord(char) % 122] += 1

        unique_t = sum(1 for c in t_count if c > 0)  # unique char types to satisfy
        start, end = 0, -1
        positives = 0 # number of characters in t satisfied by the window
        opt = (0, float('infinity'))

        while end < len(s):
            while positives < unique_t and end < len(s):
                end += 1
                if end == len(s):
                    break
                b = s[end]
                b_i = ord(b) % 122
                window_count[b_i] += 1
                if t_count[b_i] > 0 and window_count[b_i] == t_count[b_i]:
                    positives += 1
            
            # If we exhausted s without satisfying t, no further windows are possible
            if positives < unique_t:
                break

            # Shrink until it's insufficient to find minimal sufficiency.            
            while positives == unique_t and start <= end:
                if opt[1] - opt[0] > end - start:
                    opt = (start, end)

                a = s[start]
                a_i = ord(a) % 122
                if t_count[a_i] > 0 and window_count[a_i] == t_count[a_i]:
                    positives -= 1
                window_count[a_i] -= 1
                start += 1
        
        if opt[1] == float('infinity'):
            return ""
        else:
            return s[opt[0]: opt[1]+1]

    def greedy_minWindow_broken(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""
        window_count = [0 for _ in range(122)]
        t_count = deepcopy(window_count)
        for char in t:
            t_count[ord(char) % 122] += 1
        for char in s:
            window_count[ord(char) % 122] += 1


        # run through the window
        start, end = 0, len(s) - 1
        opt = (0, -1)
        while start <= end:
            a = s[start]
            b = s[end]
            a_i = ord(a) % 122
            b_i = ord(b) % 122

            if t_count[a_i] == 0:
                window_count[a_i] -= 1
                start += 1
            elif t_count[b_i] == 0:
                window_count[b_i] -= 1
                end -= 1
            
            elif all( t_count[ord(c) % 122] <= window_count[ord(c) % 122] for c in t):
                # print("This is a sufficient window")
                # print([f'{c}: {window_count[ord(c) % 122]}' for c in t])
                # print(f'start: {start}, end: {end}')
                # print(s[start:end+1])
                opt = (start,end)
                window_count[a_i] -= 1
                window_count[b_i] -= 1
                start += 1
                end -= 1
            else:
                # print("This is an insufficient window")
                break
        
        return s[opt[0]:opt[1]+1]



    def _minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t): return ""

        window = dict.fromkeys([_ for _ in t], 0)
        t_letters = deepcopy(window)
        for letter in t:
            t_letters[letter] += 1
        for letter in s:
            if letter in t_letters:
                window[letter] +=  1
        print(window)
        print(t_letters)

        # Now to manipulate the min_window
        a = 0
        b = len(s)-1
        min_window = (0,0)
        while a <= b:
            # check if windows can be paired
            found = True
            for letter in t:
                if window[letter] < t_letters[letter]:
                    found = False
                    break
            if found == True:
                min_window = (a,b)
            
            # remove letters from min_window and update dicts. 
            if s[a] not in t_letters:
                a += 1
            elif s[a] in window:
                    s[a] -=1
            
            if s[b] not in t_letters:
                b -= 1
            if s[a] in window:
                s[b] -=1
                    
        
            
        