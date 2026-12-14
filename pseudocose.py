""" 

FUNCTION DES_ENCRYPT(plaintext[64], key[64]):
    subkeys ← GENERATE_SUBKEYS(key)
    bits    ← IP(plaintext)
    L, R    ← bits[1..32], bits[33..64]

    FOR i FROM 1 TO 16:
        temp ← R
        R    ← L XOR F(R, subkeys[i])
        L    ← temp
    END FOR

    RETURN FP(R ‖ L)                
END FUNCTION

FUNCTION F(R[32], K[48]):
    X ← EXPANSION(R)                 
    X ← X XOR K
    FOR j FROM 1 TO 8:
        blok ← X[6 bit ke-j]
        baris ← bit1 ‖ bit6 ; kolom ← bit2..bit5
        Y[j] ← SBOX[j][baris][kolom] 
    END FOR
    RETURN PERMUTATION_P(Y)          
END FUNCTION

FUNCTION GENERATE_SUBKEYS(key[64]):
    k ← PC1(key)                    
    C, D ← k[1..28], k[29..56]
    FOR i FROM 1 TO 16:
        C ← ROTATE_LEFT(C, SHIFT[i])
        D ← ROTATE_LEFT(D, SHIFT[i])
        subkeys[i] ← PC2(C ‖ D)     
    END FOR
    RETURN subkeys
END FUNCTION

// DEKRIPSI: sama dengan DES_ENCRYPT, tetapi subkeys dipakai dari 16 → 1 """