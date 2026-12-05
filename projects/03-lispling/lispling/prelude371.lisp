; Phase 371+ additions

(define (list-two-hundred-twenty-ninth lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 229) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-two-hundred-sixteenth-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s (loop (cdr rest) (+ s (expt (car rest) 216))))))

(define (list-count-multiples-of-two-hundred-fourteen lst)
  (let loop ((rest lst) (n 0))
    (cond ((null? rest) n)
          ((= (remainder (car rest) 214) 0) (loop (cdr rest) (+ n 1)))
          (else (loop (cdr rest) n)))))

(define (list-sum-multiples-of-two-hundred-fourteen lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 214) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-two-hundred-thirteen lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 213) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

(define (list-two-hundred-thirtieth lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 230) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-two-hundred-seventeenth-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s (loop (cdr rest) (+ s (expt (car rest) 217))))))

(define (list-count-multiples-of-two-hundred-fifteen lst)
  (let loop ((rest lst) (n 0))
    (cond ((null? rest) n)
          ((= (remainder (car rest) 215) 0) (loop (cdr rest) (+ n 1)))
          (else (loop (cdr rest) n)))))

(define (list-sum-multiples-of-two-hundred-fifteen lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 215) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-two-hundred-fourteen lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 214) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))
