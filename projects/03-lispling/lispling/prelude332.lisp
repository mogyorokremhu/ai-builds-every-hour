; phase 332
(define (list-hundred-ninetieth lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 190) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-hundred-seventy-seventh-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s (loop (cdr rest) (+ s (expt (car rest) 177))))))

(define (list-count-multiples-of-hundred-seventy-five lst)
  (let loop ((rest lst) (n 0))
    (cond ((null? rest) n)
          ((= (remainder (car rest) 175) 0) (loop (cdr rest) (+ n 1)))
          (else (loop (cdr rest) n)))))

(define (list-sum-multiples-of-hundred-seventy-five lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 175) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-hundred-seventy-four lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 174) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

; phase 333
(define (list-hundred-ninety-first lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 191) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-hundred-seventy-eighth-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s (loop (cdr rest) (+ s (expt (car rest) 178))))))

(define (list-count-multiples-of-hundred-seventy-six lst)
  (let loop ((rest lst) (n 0))
    (cond ((null? rest) n)
          ((= (remainder (car rest) 176) 0) (loop (cdr rest) (+ n 1)))
          (else (loop (cdr rest) n)))))

(define (list-sum-multiples-of-hundred-seventy-six lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 176) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-hundred-seventy-five lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 175) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

; phase 334
(define (list-hundred-ninety-second lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 192) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-hundred-seventy-ninth-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s (loop (cdr rest) (+ s (expt (car rest) 179))))))

(define (list-count-multiples-of-hundred-seventy-seven lst)
  (let loop ((rest lst) (n 0))
    (cond ((null? rest) n)
          ((= (remainder (car rest) 177) 0) (loop (cdr rest) (+ n 1)))
          (else (loop (cdr rest) n)))))

(define (list-sum-multiples-of-hundred-seventy-seven lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 177) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-hundred-seventy-six lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 176) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

; phase 335
(define (list-hundred-ninety-third lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 193) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-hundred-eightieth-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s (loop (cdr rest) (+ s (expt (car rest) 180))))))

(define (list-count-multiples-of-hundred-seventy-eight lst)
  (let loop ((rest lst) (n 0))
    (cond ((null? rest) n)
          ((= (remainder (car rest) 178) 0) (loop (cdr rest) (+ n 1)))
          (else (loop (cdr rest) n)))))

(define (list-sum-multiples-of-hundred-seventy-eight lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 178) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-hundred-seventy-seven lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 177) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

; phase 336
(define (list-hundred-ninety-fourth lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 194) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-hundred-eighty-first-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s (loop (cdr rest) (+ s (expt (car rest) 181))))))

(define (list-count-multiples-of-hundred-seventy-nine lst)
  (let loop ((rest lst) (n 0))
    (cond ((null? rest) n)
          ((= (remainder (car rest) 179) 0) (loop (cdr rest) (+ n 1)))
          (else (loop (cdr rest) n)))))

(define (list-sum-multiples-of-hundred-seventy-nine lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 179) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-hundred-seventy-eight lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 178) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

; phase 337
(define (list-hundred-ninety-fifth lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 195) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-hundred-eighty-second-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s (loop (cdr rest) (+ s (expt (car rest) 182))))))

(define (list-count-multiples-of-hundred-eighty lst)
  (let loop ((rest lst) (n 0))
    (cond ((null? rest) n)
          ((= (remainder (car rest) 180) 0) (loop (cdr rest) (+ n 1)))
          (else (loop (cdr rest) n)))))

(define (list-sum-multiples-of-hundred-eighty lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 180) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-hundred-seventy-nine lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 179) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

;; Phase 338
(define (list-hundred-ninety-sixth lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 196) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-hundred-eighty-third-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s (loop (cdr rest) (+ s (expt (car rest) 183))))))

(define (list-count-multiples-of-hundred-eighty-one lst)
  (let loop ((rest lst) (n 0))
    (cond ((null? rest) n)
          ((= (remainder (car rest) 181) 0) (loop (cdr rest) (+ n 1)))
          (else (loop (cdr rest) n)))))

(define (list-sum-multiples-of-hundred-eighty-one lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 181) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-hundred-eighty lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 180) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

(define (list-hundred-ninety-seventh lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 197) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-hundred-eighty-fourth-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s (loop (cdr rest) (+ s (expt (car rest) 184))))))

(define (list-count-multiples-of-hundred-eighty-two lst)
  (let loop ((rest lst) (n 0))
    (cond ((null? rest) n)
          ((= (remainder (car rest) 182) 0) (loop (cdr rest) (+ n 1)))
          (else (loop (cdr rest) n)))))

(define (list-sum-multiples-of-hundred-eighty-two lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 182) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-hundred-eighty-one lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 181) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))
