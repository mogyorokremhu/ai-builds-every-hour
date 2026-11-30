; Phase 245+ additions (small file; append here)

; Phase 245
(define (list-hundred-third lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 103) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-ninetieth-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s
        (loop (cdr rest) (+ s (expt (car rest) 90))))))

(define (list-count-multiples-of-eighty-eight lst)
  (let loop ((rest lst) (n 0))
    (cond ((null? rest) n)
          ((= (remainder (car rest) 88) 0) (loop (cdr rest) (+ n 1)))
          (else (loop (cdr rest) n)))))

(define (list-sum-multiples-of-eighty-eight lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 88) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-eighty-seven lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 87) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

; Phase 246
(define (list-hundred-fourth lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 104) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-ninety-first-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s
        (loop (cdr rest) (+ s (expt (car rest) 91))))))

(define (list-count-multiples-of-eighty-nine lst)
  (let loop ((rest lst) (n 0))
    (cond ((null? rest) n)
          ((= (remainder (car rest) 89) 0) (loop (cdr rest) (+ n 1)))
          (else (loop (cdr rest) n)))))

(define (list-sum-multiples-of-eighty-nine lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 89) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-eighty-eight lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 88) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

; Phase 247
(define (list-hundred-fifth lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 105) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-ninety-second-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s
        (loop (cdr rest) (+ s (expt (car rest) 92))))))

(define (list-count-multiples-of-ninety lst)
  (let loop ((rest lst) (n 0))
    (cond ((null? rest) n)
          ((= (remainder (car rest) 90) 0) (loop (cdr rest) (+ n 1)))
          (else (loop (cdr rest) n)))))

(define (list-sum-multiples-of-ninety lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 90) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-eighty-nine lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 89) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

; Phase 248
(define (list-hundred-sixth lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 106) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-ninety-third-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s
        (loop (cdr rest) (+ s (expt (car rest) 93))))))

(define (list-count-multiples-of-ninety-one lst)
  (let loop ((rest lst) (n 0))
    (cond ((null? rest) n)
          ((= (remainder (car rest) 91) 0) (loop (cdr rest) (+ n 1)))
          (else (loop (cdr rest) n)))))

(define (list-sum-multiples-of-ninety-one lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 91) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-ninety lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 90) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

; Phase 249
(define (list-hundred-seventh lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 107) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-ninety-fourth-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s
        (loop (cdr rest) (+ s (expt (car rest) 94))))))

(define (list-count-multiples-of-ninety-two lst)
  (let loop ((rest lst) (n 0))
    (cond ((null? rest) n)
          ((= (remainder (car rest) 92) 0) (loop (cdr rest) (+ n 1)))
          (else (loop (cdr rest) n)))))

(define (list-sum-multiples-of-ninety-two lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 92) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-ninety-one lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 91) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

; Phase 250
(define (list-hundred-eighth lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 108) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-ninety-fifth-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s
        (loop (cdr rest) (+ s (expt (car rest) 95))))))

(define (list-count-multiples-of-ninety-three lst)
  (let loop ((rest lst) (n 0))
    (cond ((null? rest) n)
          ((= (remainder (car rest) 93) 0) (loop (cdr rest) (+ n 1)))
          (else (loop (cdr rest) n)))))

(define (list-sum-multiples-of-ninety-three lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 93) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-ninety-two lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 92) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

; Phase 251
(define (list-hundred-ninth lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 109) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-ninety-sixth-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s
        (loop (cdr rest) (+ s (expt (car rest) 96))))))

(define (list-count-multiples-of-ninety-four lst)
  (let loop ((rest lst) (n 0))
    (cond ((null? rest) n)
          ((= (remainder (car rest) 94) 0) (loop (cdr rest) (+ n 1)))
          (else (loop (cdr rest) n)))))

(define (list-sum-multiples-of-ninety-four lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 94) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-ninety-three lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 93) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

; Phase 252
(define (list-hundred-tenth lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 110) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-ninety-seventh-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s
        (loop (cdr rest) (+ s (expt (car rest) 97))))))

(define (list-count-multiples-of-ninety-five lst)
  (let loop ((rest lst) (n 0))
    (cond ((null? rest) n)
          ((= (remainder (car rest) 95) 0) (loop (cdr rest) (+ n 1)))
          (else (loop (cdr rest) n)))))

(define (list-sum-multiples-of-ninety-five lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 95) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-ninety-four lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 94) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

;; ---- phase 253 ----
(define (list-hundred-eleventh lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 111) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-ninety-eighth-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s
        (loop (cdr rest) (+ s (expt (car rest) 98))))))

(define (list-count-multiples-of-ninety-six lst)
  (let loop ((rest lst) (n 0))
    (cond ((null? rest) n)
          ((= (remainder (car rest) 96) 0) (loop (cdr rest) (+ n 1)))
          (else (loop (cdr rest) n)))))

(define (list-sum-multiples-of-ninety-six lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 96) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-ninety-five lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 95) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

;; ---- phase 254 ----
(define (list-hundred-twelfth lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 112) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-ninety-ninth-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s
        (loop (cdr rest) (+ s (expt (car rest) 99))))))

(define (list-count-multiples-of-ninety-seven lst)
  (let loop ((rest lst) (n 0))
    (cond ((null? rest) n)
          ((= (remainder (car rest) 97) 0) (loop (cdr rest) (+ n 1)))
          (else (loop (cdr rest) n)))))

(define (list-sum-multiples-of-ninety-seven lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 97) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-ninety-six lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 96) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

;; ---- phase 255 ----
(define (list-hundred-thirteenth lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 113) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-hundredth-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s
        (loop (cdr rest) (+ s (expt (car rest) 100))))))

(define (list-count-multiples-of-ninety-eight lst)
  (let loop ((rest lst) (n 0))
    (cond ((null? rest) n)
          ((= (remainder (car rest) 98) 0) (loop (cdr rest) (+ n 1)))
          (else (loop (cdr rest) n)))))

(define (list-sum-multiples-of-ninety-eight lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 98) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-ninety-seven lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 97) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))
