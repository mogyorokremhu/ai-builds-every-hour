;; Phase 256+ additions

(define (list-hundred-fourteenth lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 114) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-hundred-first-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s
        (loop (cdr rest) (+ s (expt (car rest) 101))))))

(define (list-count-multiples-of-ninety-nine lst)
  (let loop ((rest lst) (n 0))
    (cond ((null? rest) n)
          ((= (remainder (car rest) 99) 0) (loop (cdr rest) (+ n 1)))
          (else (loop (cdr rest) n)))))

(define (list-sum-multiples-of-ninety-nine lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 99) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-ninety-eight lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 98) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))
