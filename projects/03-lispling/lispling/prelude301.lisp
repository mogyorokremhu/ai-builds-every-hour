; Phase 301+ prelude additions

(define (list-hundred-fifty-ninth lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 159) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-hundred-forty-sixth-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s
        (loop (cdr rest) (+ s (expt (car rest) 146))))))

(define (list-count-multiples-of-hundred-forty-four lst)
  (let loop ((rest lst) (n 0))
    (cond ((null? rest) n)
          ((= (remainder (car rest) 144) 0) (loop (cdr rest) (+ n 1)))
          (else (loop (cdr rest) n)))))

(define (list-sum-multiples-of-hundred-forty-four lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 144) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-hundred-forty-three lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 143) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

; Phase 302

(define (list-hundred-sixtieth lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 160) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-hundred-forty-seventh-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s
        (loop (cdr rest) (+ s (expt (car rest) 147))))))

(define (list-count-multiples-of-hundred-forty-five lst)
  (let loop ((rest lst) (n 0))
    (cond ((null? rest) n)
          ((= (remainder (car rest) 145) 0) (loop (cdr rest) (+ n 1)))
          (else (loop (cdr rest) n)))))

(define (list-sum-multiples-of-hundred-forty-five lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 145) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-hundred-forty-four lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 144) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

; ---- phase 303 ----
(define (list-hundred-sixty-first lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 161) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-hundred-forty-eighth-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s
        (loop (cdr rest) (+ s (expt (car rest) 148))))))

(define (list-count-multiples-of-hundred-forty-six lst)
  (let loop ((rest lst) (n 0))
    (cond ((null? rest) n)
          ((= (remainder (car rest) 146) 0) (loop (cdr rest) (+ n 1)))
          (else (loop (cdr rest) n)))))

(define (list-sum-multiples-of-hundred-forty-six lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 146) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-hundred-forty-five lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 145) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

; ---- phase 304 ----
(define (list-hundred-sixty-second lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 162) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-hundred-forty-ninth-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s (loop (cdr rest) (+ s (expt (car rest) 149))))))

(define (list-count-multiples-of-hundred-forty-seven lst)
  (let loop ((rest lst) (c 0))
    (cond ((null? rest) c)
          ((= (remainder (car rest) 147) 0) (loop (cdr rest) (+ c 1)))
          (else (loop (cdr rest) c)))))

(define (list-sum-multiples-of-hundred-forty-seven lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 147) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-hundred-forty-six lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 146) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

; ---- phase 305 ----
(define (list-hundred-sixty-third lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 163) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-hundred-fiftieth-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s (loop (cdr rest) (+ s (expt (car rest) 150))))))

(define (list-count-multiples-of-hundred-forty-eight lst)
  (let loop ((rest lst) (c 0))
    (cond ((null? rest) c)
          ((= (remainder (car rest) 148) 0) (loop (cdr rest) (+ c 1)))
          (else (loop (cdr rest) c)))))

(define (list-sum-multiples-of-hundred-forty-eight lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 148) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-hundred-forty-seven lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 147) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

; Phase 306
(define (list-hundred-sixty-fourth lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 164) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-hundred-fifty-first-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s (loop (cdr rest) (+ s (expt (car rest) 151))))))

(define (list-count-multiples-of-hundred-forty-nine lst)
  (let loop ((rest lst) (c 0))
    (cond ((null? rest) c)
          ((= (remainder (car rest) 149) 0) (loop (cdr rest) (+ c 1)))
          (else (loop (cdr rest) c)))))

(define (list-sum-multiples-of-hundred-forty-nine lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 149) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-hundred-forty-eight lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 148) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

; Phase 307
(define (list-hundred-sixty-fifth lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 165) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-hundred-fifty-second-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s (loop (cdr rest) (+ s (expt (car rest) 152))))))

(define (list-count-multiples-of-hundred-fifty lst)
  (let loop ((rest lst) (c 0))
    (cond ((null? rest) c)
          ((= (remainder (car rest) 150) 0) (loop (cdr rest) (+ c 1)))
          (else (loop (cdr rest) c)))))

(define (list-sum-multiples-of-hundred-fifty lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 150) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-hundred-forty-nine lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 149) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

; Phase 308
(define (list-hundred-sixty-sixth lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 166) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-hundred-fifty-third-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s (loop (cdr rest) (+ s (expt (car rest) 153))))))

(define (list-count-multiples-of-hundred-fifty-one lst)
  (let loop ((rest lst) (c 0))
    (cond ((null? rest) c)
          ((= (remainder (car rest) 151) 0) (loop (cdr rest) (+ c 1)))
          (else (loop (cdr rest) c)))))

(define (list-sum-multiples-of-hundred-fifty-one lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 151) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-hundred-fifty lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 150) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

(define (list-hundred-sixty-seventh lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 167) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-hundred-fifty-fourth-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s (loop (cdr rest) (+ s (expt (car rest) 154))))))

(define (list-count-multiples-of-hundred-fifty-two lst)
  (let loop ((rest lst) (c 0))
    (cond ((null? rest) c)
          ((= (remainder (car rest) 152) 0) (loop (cdr rest) (+ c 1)))
          (else (loop (cdr rest) c)))))

(define (list-sum-multiples-of-hundred-fifty-two lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 152) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-hundred-fifty-one lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 151) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

;; Phase 310
(define (list-hundred-sixty-eighth lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 168) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-hundred-fifty-fifth-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s (loop (cdr rest) (+ s (expt (car rest) 155))))))

(define (list-count-multiples-of-hundred-fifty-three lst)
  (let loop ((rest lst) (c 0))
    (cond ((null? rest) c)
          ((= (remainder (car rest) 153) 0) (loop (cdr rest) (+ c 1)))
          (else (loop (cdr rest) c)))))

(define (list-sum-multiples-of-hundred-fifty-three lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 153) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-hundred-fifty-two lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 152) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

;; Phase 311
(define (list-hundred-sixty-ninth lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 169) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-hundred-fifty-sixth-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s (loop (cdr rest) (+ s (expt (car rest) 156))))))

(define (list-count-multiples-of-hundred-fifty-four lst)
  (let loop ((rest lst) (c 0))
    (cond ((null? rest) c)
          ((= (remainder (car rest) 154) 0) (loop (cdr rest) (+ c 1)))
          (else (loop (cdr rest) c)))))

(define (list-sum-multiples-of-hundred-fifty-four lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 154) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-hundred-fifty-three lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 153) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

;; Phase 312
(define (list-hundred-seventieth lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 170) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-hundred-fifty-seventh-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s (loop (cdr rest) (+ s (expt (car rest) 157))))))

(define (list-count-multiples-of-hundred-fifty-five lst)
  (let loop ((rest lst) (c 0))
    (cond ((null? rest) c)
          ((= (remainder (car rest) 155) 0) (loop (cdr rest) (+ c 1)))
          (else (loop (cdr rest) c)))))

(define (list-sum-multiples-of-hundred-fifty-five lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 155) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-hundred-fifty-four lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 154) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

(define (list-hundred-seventy-first lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 171) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-hundred-fifty-eighth-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s (loop (cdr rest) (+ s (expt (car rest) 158))))))

(define (list-count-multiples-of-hundred-fifty-six lst)
  (let loop ((rest lst) (c 0))
    (cond ((null? rest) c)
          ((= (remainder (car rest) 156) 0) (loop (cdr rest) (+ c 1)))
          (else (loop (cdr rest) c)))))

(define (list-sum-multiples-of-hundred-fifty-six lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 156) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-hundred-fifty-five lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 155) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))

; ---- phase 314 ----
(define (list-hundred-seventy-second lst)
  (let loop ((rest lst) (i 1))
    (cond ((null? rest) '())
          ((= i 172) (car rest))
          (else (loop (cdr rest) (+ i 1))))))

(define (list-sum-hundred-fifty-ninth-powers lst)
  (let loop ((rest lst) (s 0))
    (if (null? rest) s (loop (cdr rest) (+ s (expt (car rest) 159))))))

(define (list-count-multiples-of-hundred-fifty-seven lst)
  (let loop ((rest lst) (c 0))
    (cond ((null? rest) c)
          ((= (remainder (car rest) 157) 0) (loop (cdr rest) (+ c 1)))
          (else (loop (cdr rest) c)))))

(define (list-sum-multiples-of-hundred-fifty-seven lst)
  (let loop ((rest lst) (s 0))
    (cond ((null? rest) s)
          ((= (remainder (car rest) 157) 0) (loop (cdr rest) (+ s (car rest))))
          (else (loop (cdr rest) s)))))

(define (list-product-multiples-of-hundred-fifty-six lst)
  (let loop ((rest lst) (p 1))
    (cond ((null? rest) p)
          ((= (remainder (car rest) 156) 0) (loop (cdr rest) (* p (car rest))))
          (else (loop (cdr rest) p)))))
