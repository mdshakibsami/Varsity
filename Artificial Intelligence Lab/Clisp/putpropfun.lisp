(defun putprop (symbol value property)
    (setf(get symbol value property)))

(putprop 'employee 'shakib 'name)
(putprop 'employee 'Manger 'rank)

(format "Name = ~A~%" (get 'employee 'name))
(format "Name = ~A~%" (get 'employee 'rank))