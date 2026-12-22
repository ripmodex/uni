# autor: Botond Ezved INDEX SV58-2026

.section .data

	predznak: .long 0		# negative = 1, positive = 0
	
	negative: .long 0		# negative broj sum
	neglen: .long 0
	arit_neg: .long 0
	
	positive: .long 0		# positive broj sum
	poslen: .long 0
	arit_pos: .long 0
	
	unesite_msg: .ascii "Unesite niz: \0"
	unesite_len = . - unesite_msg
	
	#rezultat_msg: .ascii "Rezultat greske je: \0"
	#rezultat_len = . - rezultat_msg
	
	maxlen = 50
	prompt: .fill maxlen, 1, 42
	#prompt: .ascii "1 -1 +2 -2 -3 3\n"
	prompt_len: .long 0
	
	aritmetika_pos: .ascii "Veca je aritmeticka sredina negativnih brojeva!\n\0"
	aritmetika_pos_len = . - aritmetika_pos
	
	aritmetika_neg: .ascii "Veca je aritmeticka sredina pozitivnih brojeva!\n\0"
	aritmetika_neg_len = . - aritmetika_neg
	
	aritmetika_isto: .ascii "Iste su aritmeticke sredine pozitivnih i negativnih brojeva!\n\0"
	aritmetika_isto_len = . - aritmetika_isto
	
	gresrez: .ascii "Rezultat greske je: \0"
	gresrez_len = . - gresrez
	
	greska: .ascii "0\0"
	greska_len = . - greska

.section .text
.global main
main:
	movl $4, %eax			# write unesite_msg
	movl $1, %ebx
	movl $unesite_msg, %ecx
	movl $unesite_len, %edx
	int $0x80
	
	movl $3, %eax			# read prompt
	movl $0, %ebx
	movl $prompt, %ecx
	movl $maxlen, %edx		
	int $0x80
	
	movl $prompt, %eax		# prompt adress
	movl $0, %esi			# prompt len
	
promptlen:
	cmpb $10, (%eax, %esi, 1)
	je krajprompt
	
	incl %esi
	jmp promptlen
	
krajprompt:
	movb $0, (%eax, %esi, 1)	# kimaradt a string vege, megint byte !!!
	#decl %esi			# len bez \n
	movl %esi, prompt_len
	
	movl $prompt, %edi		# string adress
	movl $10, %ebx			# baza = 10
	movl $0, %eax			# rezultat/akumulator
	movl $0, %esi			# stepen
	
petlja:
# nagyon jegyezd meg hogy byte-ot hasznalajal figyeljel oda !!!
	cmpb $0, (%edi)
	je krajstring
	
	cmpb $'+', (%edi)
	je positivepredznak
	
	cmpb $'-', (%edi)
	je negativepredznak
	
konverzija:
	cmpb $'0', (%edi)
	jb znakgreska
	
	cmpb $'9', (%edi)
	ja znakgreska
	
	xorl %edx, %edx
	mull %ebx
	
	movb (%edi), %dl
	subb $'0', %dl
	
	addl %edx, %eax
	
	cmpl $1, predznak
	je minus
	
	addl %eax, positive
	incl poslen
	
next:
	cmpb $32, 1(%edi)	# itt is byte-ot kell nezni !!!!
	je nextnumb
	
	incl %edi		# elvileg itt kell a koviszamot atalakitani de nem tuti ez
	jmp petlja
	
minus:
	negl %eax
	addl %eax, negative
	incl neglen
	jmp next

nextnumb:
	movl $0, predznak		# uj szamoknal ures kell hogy legyen
	movl $0, %eax
	addl $2, %edi
	jmp petlja
	
positivepredznak:
	movl $0, predznak
	incl %edi		# tudtam hogy valami ki maradt, a kovi characterre lepes
	jmp konverzija
	
negativepredznak:
	movl $1, predznak
	incl %edi		# itt is ugyan az, hogy +/- ne dolgozzuk fel
	jmp konverzija
	
znakgreska:
	movl $2, %edi	# majd itt kell kilepni
	jmp end	
	
	
krajstring:
	xorl %edx, %edx
	movl positive, %eax
	divl poslen
	
	addl %edx, %eax
	xorl %edx, %edx
	movl $100, %ebx
	mull %ebx
	movl %eax, arit_pos
	
	xorl %edx, %edx
	movl negative, %eax
	negl %eax
	divl neglen
	
	addl %edx, %eax
	xorl %edx, %edx
	movl $100, %ebx
	mull %ebx
	movl %eax, arit_neg
	
	cmpl arit_pos, %eax
	je equal
	ja negative_bigger
	jb positive_bigger
	
	
equal:
	movl $4, %eax			# write aritmetika isto
	movl $1, %ebx
	movl $aritmetika_isto, %ecx
	movl $aritmetika_isto_len, %edx
	int $0x80
	
	movl $4, %eax			# write gresrez
	movl $1, %ebx
	movl $gresrez, %ecx
	movl $gresrez_len, %edx
	int $0x80

	movl $0, %edi			# greska kimeneteli kodja
	
	movl $greska, %eax		# greska txt adress
	movl %edi, %ebx
	addb $'0', %bl
	movb %bl, (%eax)
	
	movl $4, %eax			# write greska broj
	movl $1, %ebx
	movl $greska, %ecx
	movl $greska_len, %edx	
	int $0x80
	
	jmp end	
	
negative_bigger:
	movl $4, %eax			# write aritmetika isto
	movl $1, %ebx
	movl $aritmetika_neg, %ecx
	movl $aritmetika_neg_len, %edx
	int $0x80
	
	movl $4, %eax			# write gresrez
	movl $1, %ebx
	movl $gresrez, %ecx
	movl $gresrez_len, %edx
	int $0x80

	movl $0, %edi			# greska kimeneteli kodja
	
	movl $greska, %eax		# greska txt adress
	movl %edi, %ebx
	addb $'0', %bl
	movb %bl, (%eax)
	
	movl $4, %eax			# write greska broj
	movl $1, %ebx
	movl $greska, %ecx
	movl $greska_len, %edx	
	int $0x80
	
	jmp end	

positive_bigger:
	movl $4, %eax			# write aritmetika isto
	movl $1, %ebx
	movl $aritmetika_pos, %ecx
	movl $aritmetika_pos_len, %edx
	int $0x80
	
	movl $4, %eax			# write gresrez
	movl $1, %ebx
	movl $gresrez, %ecx
	movl $gresrez_len, %edx
	int $0x80

	movl $0, %edi			# greska kimeneteli kodja
	
	movl $greska, %eax		# greska txt adress
	movl %edi, %ebx
	addb $'0', %bl
	movb %bl, (%eax)
	
	movl $4, %eax			# write greska broj
	movl $1, %ebx
	movl $greska, %ecx
	movl $greska_len, %edx	
	int $0x80
	
	jmp end	
		
end:
	movl $1, %eax
	movl %edi, %ebx	# meg tortenhet hogy itt valamit vissza kell kuldeni
	int $0x80


