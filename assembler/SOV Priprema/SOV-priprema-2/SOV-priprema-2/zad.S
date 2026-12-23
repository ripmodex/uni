# Botond Ezved SV58-2026

# <namirnica>: P-<broj proteina> C-<broj ugljenih-hidrata> F-<broj masti>

.section .data
    poruka_unos: .ascii "Unesite namirnice:\n"
    poruka_unos_len = . - poruka_unos
    
    poruka_greska: .ascii "Pogresna oznaka makro-nutrijenta.\n"
    poruka_greska_len = . - poruka_greska
    
    poruka_kalorije: .ascii "Ukupno kalorija: "
    poruka_kalorije_len = . - poruka_kalorije
    
    poruka_p: .ascii "Protein: "
    poruka_p_len = . - poruka_p
    
    poruka_c: .ascii "Ugljenih-hidrati: "
    poruka_c_len = . -poruka_c
    
    poruka_f: .ascii "Masti: "
    poruka_f_len = . - poruka_f
    
    MAX_LEN = 1000
    prompt: .fill MAX_LEN, 1, 42
    prompt_len: .long 0
    #prompt: .ascii "Jaja: P-26 C-2 F-22,Hleb: P-18 C-100 F-7,Meso: P-90 C-0 F-20,Kikiriki: P-13 C-10 F-25,Pirinac: P-5 C-56 F-1\n"
    #prompt_len = . - prompt    
    
    kalorija: .long 0
    protein: .long 0
    szenhidrat: .long 0
    masti: .long 0
    
    
    temp_kalorija: .fill 6,1,42		# max 4 length
    temp_nutrient: .fill 6,1,42		# max 3 length
    temp_len: .long 0
    
.section .text
.global main
main:
	movl $4, %eax				# write poruka unos
	movl $1, %ebx
	movl $poruka_unos, %ecx
	movl $poruka_unos_len, %edx
	int $0x80
	
	movl $3, %eax				# read prompt
	movl $0, %ebx
	movl $prompt, %ecx
	movl $MAX_LEN, %edx
	int $0x80

	movl $prompt, %eax			# prompt adress
	movl $0, %esi				# prompt length
		
promptlen:
	cmpb $10, (%eax)
	je krajprompt
	
	incl %esi
	incl %eax
	jmp promptlen
	
krajprompt:
	movl %esi, prompt_len
	
	#movl $4, %eax
	#movl $1, %ebx
	#movl $prompt, %ecx
	#movl prompt_len, %edx
	#int $0x80
	
	movl $prompt, %edi			# prompt adress
	movl $10, %ebx				# baza
	movl $0, %eax				# akumulator rezultat
	
	
work:
	cmpb $10, (%edi)
	je krajwork
	
	cmpb $':', (%edi)
	je details
	
	incl %edi
	jmp work
	
details:
	addl $2, %edi

protein_work:
	cmpb $'P', (%edi)
	jne greska
	
	incl %edi
	
protein_racunati:
	incl %edi				# kell, hogy novljuk a stringet
	cmpb $'0', (%edi)
	jb greska
	
	cmpb $'9', (%edi)
	ja greska
	
	xorl %edx, %edx
	mull %ebx
	jc greska
	
	movb (%edi), %dl
	subb $'0', %dl
	
	addl %edx, %eax
	jc greska
	
	cmpb $32, 1(%edi)
	jne protein_racunati
	
	xorl %edx, %edx				# kell az akumulatort szorozni 4el
	movl $4, %ecx
	mull %ecx
	
	addl %eax, protein
	addl %eax, kalorija
	xorl %eax, %eax				# le kell nullazni az akumulatort
	
	addl $2, %edi
	
szenhidrat_work:
	cmpb $'C', (%edi)
	jne greska
		
	incl %edi				# kell hogy tobb jegyure is mukodjon
	
szenhidrat_racunati:
	incl %edi
	cmpb $'0', (%edi)
	jb greska
	
	cmpb $'9', (%edi)
	ja greska
	
	xorl %edx, %edx
	mull %ebx
	jc greska
	
	movb (%edi), %dl
	subb $'0', %dl
	
	addl %edx, %eax
	jc greska
	
	cmpb $32, 1(%edi)
	jne szenhidrat_racunati
	
	xorl %edx, %edx				# kimaradt az akkumulator beszorzasa 4-el
	movl $4, %ecx
	mull %ecx
	
	addl %eax, szenhidrat
	addl %eax, kalorija
	xorl %eax, %eax
	
	addl $2, %edi				# valamiert muszaj elotte hozzadni es csak utana lehet nezni
	
masti_work:
	cmpb $'F', (%edi)
	jne greska
	
	incl %edi

masti_racunati:
	incl %edi
	cmpb $'0', (%edi)
	jb greska
	
	cmpb $'9', (%edi)
	ja greska
	
	xorl %edx, %edx
	mull %ebx
	jc greska
	
	movb (%edi), %dl
	subb $'0', %dl
	
	addl %edx, %eax
	jc greska
	
	#cmpb $32, 1(%edi)			# itt nem szokozt kell nezni, hanem ide kell a vesszo vagy \n
	
	cmpb $10, 1(%edi)
	je last_work
	
	cmpb $',', 1(%edi)
	jne masti_racunati
	je next_work
	
	jmp greska

next_work:
	xorl %edx, %edx				# zsirkoat szorozni kell 9el
	movl $9, %ecx
	mull %ecx
	
	addl %eax, masti
	addl %eax, kalorija
	xorl %eax, %eax
	
	jmp work

last_work:
	xorl %edx, %edx				# zsirkoat szorozni kell 9el
	movl $9, %ecx
	mull %ecx
	
	addl %eax, masti
	addl %eax, kalorija
	xorl %eax, %eax
	
	jmp krajwork
	
greska:
	movl $4, %eax				# write greska
	movl $1, %ebx
	movl $poruka_greska, %ecx
	movl $poruka_greska_len, %edx
	int $0x80
	
	movl $1, %edi
	
	jmp end

krajwork:
# itt kell majd a kiirast es a szambol stringbe konvertalast csinalni
	
	movl $4, %eax				# write kalorija poruka
	movl $1, %ebx
	movl $poruka_kalorije, %ecx
	movl $poruka_kalorije_len, %edx
	int $0x80
	
	movl $temp_kalorija, %edi		# temp string adress
	movl $10, %ebx				# baza
	movl kalorija, %eax			# kalorija value, nem kell $ mert itt nem a cim kell hanem a value	
	movl $0, %esi				# counter
	
kalorija_konverzija:
	xorl %edx, %edx
	divl %ebx
	
	# ki maradt a stringbe teves az osszeadas
	addb $'0', %dl
	movb %dl, (%edi)
	
	incl %esi
	incl %edi
	
	andl %eax, %eax
	jnz kalorija_konverzija
	
	movl $temp_kalorija, %ebx	# temp kalorija adress
	movl $0, %edx		# first char
	movl %esi, temp_len	# save the last empty location
	decl %esi		# last char
	
kalorija_rotate:
	cmpl %edx, %esi		# forditva volt a feltetel
	jbe kalorija_done
	
	movb (%ebx, %edx, 1), %al	# first char
	movb (%ebx, %esi, 1), %cl	# last char
	
	movb %al, (%ebx, %esi, 1)	# new last
	movb %cl, (%ebx, %edx, 1)	# new first
	
	incl %edx	# leptetni kell oket rotatenel a megfelelo iranyba !!!
	decl %esi	# ezek kimaradtak
	jmp kalorija_rotate
	
kalorija_done:
	#movl temp_len, %esi
	#movl (%edx, %esi, 1), %edi
	movb $10, (%edi)
	incl temp_len	# kell novelni ha teszunk hozza egy uj sort
	#movl %esi, temp_len
	#movb $0, temp_kalorija(, %esi, 1)
	# lehet kell a vegere \0-t tenni -> nem kell, meg a tobbi sem felesleges
	
	movl $4, %eax
	movl $1, %ebx
	movl $temp_kalorija, %ecx
	movl temp_len, %edx
	int $0x80
	
	movl $0, temp_len
	movl $temp_nutrient, %edi	# temp protein adress
	
	xorl %edx, %edx			# kimaradt az hogy vissza kell alakitani az alapra
	movl $4, %ecx
	movl protein, %eax		# value protein
	divl %ecx			# mar jo erteket vesz fel majd
	movl %eax, protein		# helyes ertek a proteinnek
	
	movl $10, %ebx			# baza
	movl $0, %esi			# counter
	
protein_konverzija:
	xorl %edx, %edx
	divl %ebx
	
	addb $'0', %dl			# int -> string
	movb %dl, (%edi)
	
	incl %edi
	incl %esi
	andl %eax, %eax			# check if eax 0
	jnz protein_konverzija
	
	movl %esi, temp_len		# save the end of string
	movl $temp_nutrient, %ebx	# adress for temp string
	
	movl $0, %edx			# first char
	decl %esi			# last char
	
protein_rotate:
	cmpl %edx, %esi
	jbe protein_done
	
	movb (%ebx, %edx, 1), %al	# first
	movb (%ebx, %esi, 1), %cl	# last
	
	movb %al, (%ebx, %esi, 1)	# new last
	movb %cl, (%ebx, %edx, 1)	# new first
	
	incl %edx
	decl %esi
	jmp protein_rotate
	
protein_done:
	movb $'g', (%edi)		# giving the last used index the g
	incl %edi
	movb $10, (%edi)
	addl $2, temp_len		# giving 2 space more, because of the last 3 rows
	
	movl $4, %eax
	movl $1, %ebx
	movl $poruka_p, %ecx
	movl $poruka_p_len, %edx
	int $0x80
	
	movl $4, %eax
	movl $1, %ebx
	movl $temp_nutrient, %ecx
	movl temp_len, %edx
	int $0x80

	movl $0, temp_len		# lehet jo ha elotte le nullazuk
	movl $temp_nutrient, %edi	# temp szenhidrat adress
	
	xorl %edx, %edx
	movl szenhidrat, %eax		# szenhidrat value
	movl $4, %ecx
	divl %ecx
	movl %eax, szenhidrat		# helyes erteke a szenhidratnak, visszaalitva
	
	movl $10, %ebx			# baza
	movl $0, %esi			# counter
	
szenhidrat_konverzija:
	xorl %edx, %edx
	divl %ebx
	
	addb $'0', %dl
	movb %dl, (%edi)
	
	incl %edi
	incl %esi
	
	andl %eax, %eax
	jnz szenhidrat_konverzija
	
	movl $temp_nutrient, %ebx		# temp szenhidrat adress elejetol megint
	movl %esi, temp_len			# elmenjtuk a hosszt kesobbre
	decl %esi				# utolso karakter ami kell
	movl $0, %edx				# elso karakter
	
szenhidrat_rotate:
	cmpl %edx, %esi
	jbe szenhidrat_done
	
	movb (%ebx, %edx, 1), %al		# first char
	movb (%ebx, %esi, 1), %cl		# last char
	
	movb %al, (%ebx, %esi, 1)		# new last char
	movb %cl, (%ebx, %edx, 1)		# new first char
	
	incl %edx	# increase first
	decl %esi	# decrease last
	jmp szenhidrat_rotate
	
szenhidrat_done:
	movb $'g', (%edi)		# elozo helyen abba hagyotnal teszuk a g-t
	incl %edi
	movb $10, (%edi)		# egyel ra tesszuk az \n-t
	addl $2, temp_len		# uj hosszat novelni kell kettovel az elozoek miatt
	
	movl $4, %eax
	movl $1, %ebx
	movl $poruka_c, %ecx
	movl $poruka_c_len, %edx
	int $0x80
	
	movl $4, %eax
	movl $1, %ebx
	movl $temp_nutrient, %ecx
	movl temp_len, %edx		# kibaszottul nem kell a dollar jel, mar megint itt kurtad el es basztad a rezet
	int $0x80
	
	movl $0, temp_len
	movl $temp_nutrient, %edi	# temp masti adress
	
	xorl %edx, %edx
	movl masti, %eax		# masti value
	movl $9, %ecx
	divl %ecx
	movl %eax, masti		# helyes ertek a mastinak, vissza allitva
		
	movl $0, %esi			# counter for length
	movl $10, %ebx			# baza
	
masti_konverzija:
	xorl %edx, %edx
	divl %ebx
	
	addb $'0', %dl
	movb %dl, (%edi)
	
	incl %edi
	incl %esi
	
	andl %eax, %eax
	jnz masti_konverzija
	
	movl $temp_nutrient, %ebx	# getting the temp string base
	movl %esi, temp_len		# saving the len for late
	decl %esi			# last char
	movl $0, %edx			# first char
	
masti_rotate:
	cmpl %edx, %esi
	jbe masti_done
	
	movb (%ebx, %edx, 1), %al	# first char
	movb (%ebx, %esi, 1), %cl	# last char
	
	movb %al, (%ebx, %esi, 1)	# new last char
	movb %cl, (%ebx, %edx, 1)	# new first char
	
	incl %edx
	decl %esi
	jmp masti_rotate
	
masti_done:
# megint elfelejted hogy byte ot kell irni
	movb $'g', (%edi)		# the last post from before, putting g there (Lao G, xddd)
	incl %edi
	movb $10, (%edi)		# putting the new line there for good measure xdd
	addl $2, temp_len
	# gone insane, maybe, too late to go back, xddd
	
	movl $4, %eax
	movl $1, %ebx
	movl $poruka_f, %ecx
	movl $poruka_f_len, %edx
	int $0x80
	
	movl $4, %eax
	movl $1, %ebx
	movl $temp_nutrient, %ecx
	movl temp_len, %edx
	int $0x80
	
	movl $0, %edi
	jmp end
	
end:
	movl $1, %eax
	movl %edi, %ebx
	int $0x80
