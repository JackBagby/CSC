import time 

DNA_seq_1 = 'tgggtatttc'
DNA_seq_2 = 'aatgatacaggacctctgatccgcgaataagttagtgccccgctatggactcgaatgcatctctgtaaacattccgattggggttttcaatgaccgacca'
DNA_seq_3 = DNA_seq_2 * 10
DNA_seq_4 = DNA_seq_3 * 10
 
bp = 'T'
def time_functions(DNA_seq, bp, time_function):
    DNA_seq = DNA_seq.upper()
    count = 0
    index = 0

    start_time = time_function()
    while index < len(DNA_seq):
        if bp == DNA_seq[index]:
            count += 1
        index += 1
    end_time = time_function()
    print('\nOur while count:', count, '\nfor sequence length:', len(DNA_seq))
    while_time = end_time - start_time
    print('Time taken for while loop:', while_time)

    start_time = time_function()
    print('\nstr.count():', DNA_seq.count(bp))
    end_time = time_function()

    print('Time taken for str.count():', end_time - start_time, '\nhow much faster str.count() is :', while_time / (end_time - start_time), '\n-----------------------------------')

time_functions(DNA_seq_1, bp, time.time)
time_functions(DNA_seq_2, bp, time.time)
time_functions(DNA_seq_3, bp, time.time)
time_functions(DNA_seq_4, bp, time.time)
time_functions(DNA_seq_1, bp, time.process_time)
time_functions(DNA_seq_2, bp, time.process_time)
time_functions(DNA_seq_3, bp, time.process_time)
time_functions(DNA_seq_4, bp, time.process_time)