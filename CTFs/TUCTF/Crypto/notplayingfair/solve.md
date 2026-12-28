# notplayingfair (Crypto, 244 solves)

Playfair cipher ("not playing FAIR" + "boxes" = 5x5 Playfair square).
Key via acrostic of the first sentence: first letters of
"Totally Hecked Everything, When Ordeals Reward Determination, Invest
Succulently, Happy All Rewarded Vetted Entaglement Sensually Taken"
= THEWORDISHARVEST -> key = "harvest".

Ciphertext: xpxhhrjzkzlebvvydasqvkkoahcr
Playfair decrypt (i/j merged) -> yourealxlydzcryptedmyciphebv
De-padding the X/Z/BV fillers -> "you really decrypted my cipher"

Candidate flag: TUCTF{youreallydecryptedmycipher}
(decryption confirmed; exact wrapping not verified since we do not submit)
