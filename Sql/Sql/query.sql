SELECT snum, sname, city, comm FROM salespeople; 


SELECT DISTINCT snum FROM orders; 


SELECT sname, comm FROM salespeople WHERE city = 'London'; 


SELECT * FROM cust WHERE rating = 100; 


SELECT onum, amt, odate FROM orders; 


SELECT * FROM cust WHERE city = 'San Jose' AND rating > 200; 


SELECT * FROM cust WHERE city = 'San Jose' OR rating > 200; 


SELECT * FROM orders WHERE amt > 1000; 


SELECT sname, city FROM salespeople WHERE city = 'London' AND comm > 0.10; 


SELECT * FROM cust WHERE rating > 100 OR city = 'Rome'; 


SELECT * FROM salespeople WHERE city IN ('Barcelona', 'London'); 


SELECT * FROM salespeople WHERE comm > 0.10 AND comm < 0.12; 


SELECT * FROM cust WHERE city IS NULL; 


SELECT * FROM orders WHERE odate IN ('03-OCT-94', '04-OCT-94'); 


SELECT * FROM cust WHERE snum IN (SELECT snum FROM salespeople WHERE sname IN ('Peel', 'Motika')); 


SELECT * FROM cust WHERE cname LIKE 'A%' OR cname LIKE 'B%'; 


SELECT * FROM orders WHERE amt IS NOT NULL AND amt != 0; 


SELECT COUNT(DISTINCT snum) FROM orders; 


SELECT snum, odate, MAX(amt) FROM orders GROUP BY snum, odate; 


SELECT snum, MAX(amt) FROM orders GROUP BY snum HAVING MAX(amt) > 3000; 


SELECT odate FROM orders GROUP BY odate ORDER BY SUM(amt) DESC LIMIT 1; 


SELECT COUNT(*) FROM orders WHERE odate = '03-OCT-94'; 


SELECT COUNT(DISTINCT city) FROM cust WHERE city IS NOT NULL; 


SELECT cnum, MIN(amt) FROM orders GROUP BY cnum; 


SELECT MIN(cname) FROM cust WHERE cname LIKE 'G%'; 

SELECT 'For ' || odate || ' there are ' || COUNT(*) || ' orders' FROM orders GROUP BY odate; 


SELECT onum, snum, amt * 0.12 FROM orders; 

SELECT 'For the city ' || city || ', the highest rating is : ' || MAX(rating) FROM cust GROUP BY city; 


SELECT odate, SUM(amt) FROM orders GROUP BY odate ORDER BY 2 DESC; 


SELECT sname, cname, salespeople.city FROM salespeople, cust WHERE salespeople.city = cust.city; 


SELECT cname, sname FROM cust, salespeople WHERE cust.snum = salespeople.snum; 


SELECT onum, cname FROM orders, cust WHERE orders.cnum = cust.cnum; 


SELECT onum, sname, cname FROM orders, salespeople, cust WHERE orders.snum = salespeople.snum AND orders.cnum = cust.cnum; 


SELECT cname FROM cust WHERE snum IN (SELECT snum FROM salespeople WHERE comm > 0.12); 


SELECT onum, amt * comm FROM orders, salespeople, cust WHERE orders.snum = salespeople.snum AND orders.cnum = cust.cnum AND rating > 100; 


SELECT a.cname, b.cname, a.rating FROM cust a, cust b WHERE a.rating = b.rating AND a.cnum != b.cnum; 


SELECT a.cname, b.cname, a.rating FROM cust a, cust b WHERE a.rating = b.rating AND a.cnum < b.cnum; 


SELECT cname, s1.sname, s2.sname, s3.sname FROM cust, salespeople s1, salespeople s2, salespeople s3 WHERE s1.snum < s2.snum AND s2.snum < s3.snum; 


SELECT * FROM cust WHERE city IN (SELECT city FROM cust WHERE snum = (SELECT snum FROM salespeople WHERE sname = 'Serres')); 


SELECT a.cname, b.cname, a.snum FROM cust a, cust b WHERE a.snum = b.snum AND a.cnum < b.cnum; 


SELECT a.sname, b.sname FROM salespeople a, salespeople b WHERE a.city = b.city AND a.snum < b.snum; 


SELECT a.onum, b.onum, cname FROM orders a, orders b, cust WHERE a.cnum = b.cnum AND a.onum < b.onum AND a.cnum = cust.cnum; 


SELECT cname, city FROM cust WHERE rating = (SELECT rating FROM cust WHERE cname = 'Hoffman'); 


SELECT * FROM orders WHERE snum = (SELECT snum FROM salespeople WHERE sname = 'Motika'); 


SELECT * FROM orders WHERE snum = (SELECT snum FROM cust WHERE cname = 'Hoffman'); 


SELECT * FROM orders WHERE amt > (SELECT AVG(amt) FROM orders WHERE odate = '04-OCT-94'); 


SELECT AVG(comm) FROM salespeople WHERE city = 'London'; 


SELECT * FROM orders WHERE snum IN (SELECT snum FROM cust WHERE city = 'London'); 


SELECT comm FROM salespeople WHERE snum IN (SELECT snum FROM cust WHERE city = 'London'); 


SELECT * FROM cust WHERE cnum = (SELECT snum FROM salespeople WHERE sname = 'Serres') + 1000; 


SELECT COUNT(*) FROM cust WHERE rating > (SELECT AVG(rating) FROM cust WHERE city = 'San Jose'); 


SELECT * FROM orders WHERE cnum = (SELECT cnum FROM cust WHERE cname = 'Cisnerous'); 


SELECT cname, rating FROM cust WHERE cnum IN (SELECT cnum FROM orders WHERE amt > (SELECT AVG(amt) FROM orders)); 


SELECT snum, SUM(amt) FROM orders GROUP BY snum HAVING SUM(amt) > (SELECT MAX(amt) FROM orders); 


SELECT * FROM cust WHERE cnum IN (SELECT cnum FROM orders WHERE odate = '03-OCT-94'); 


SELECT sname, snum FROM salespeople WHERE snum IN (SELECT snum FROM cust GROUP BY snum HAVING COUNT(*) > 1); 


SELECT * FROM orders o WHERE snum = (SELECT snum FROM cust c WHERE c.cnum = o.cnum); 


SELECT * FROM orders o1 WHERE amt > (SELECT AVG(amt) FROM orders o2 WHERE o1.cnum = o2.cnum); 


SELECT odate, SUM(amt) FROM orders GROUP BY odate HAVING SUM(amt) > (SELECT MAX(amt) FROM orders) + 2000; 


SELECT cname, cnum FROM cust c1 WHERE rating = (SELECT MAX(rating) FROM cust c2 WHERE c1.city = c2.city); 


SELECT sname FROM salespeople s WHERE EXISTS (SELECT * FROM cust c WHERE s.city = c.city AND s.snum != c.snum); 


SELECT sname FROM salespeople s, cust c WHERE s.city = c.city AND s.snum != c.snum; 


SELECT cnum, cname, city FROM cust WHERE EXISTS (SELECT * FROM cust WHERE city = 'San Jose'); 


SELECT snum FROM cust GROUP BY snum HAVING COUNT(*) > 1; 


SELECT snum, sname, city FROM salespeople WHERE snum IN (SELECT snum FROM cust GROUP BY snum HAVING COUNT(*) > 1); 


SELECT * FROM salespeople WHERE snum IN (SELECT snum FROM cust GROUP BY snum HAVING COUNT(*) = 1); 


SELECT * FROM salespeople WHERE snum IN (SELECT snum FROM orders GROUP BY snum HAVING COUNT(*) > 1); 


SELECT * FROM salespeople s WHERE EXISTS (SELECT * FROM cust c WHERE c.snum = s.snum AND c.rating = 300); 


SELECT DISTINCT s.* FROM salespeople s JOIN cust c ON s.snum = c.snum WHERE c.rating = 300; 


SELECT * FROM salespeople s WHERE EXISTS (SELECT * FROM cust c WHERE s.city = c.city AND s.snum != c.snum); 


SELECT * FROM cust c1 WHERE snum IN (SELECT snum FROM cust c2 WHERE c1.cnum != c2.cnum AND c2.cnum IN (SELECT cnum FROM orders)); 


SELECT * FROM salespeople WHERE snum = ANY (SELECT snum FROM cust WHERE city = salespeople.city); 


SELECT * FROM salespeople s WHERE sname < ANY (SELECT cname FROM cust); 


SELECT * FROM cust WHERE rating > ANY (SELECT rating FROM cust WHERE city = 'Rome'); 


SELECT * FROM orders WHERE amt > ANY (SELECT amt FROM orders WHERE odate = '06-OCT-94'); 


SELECT * FROM orders WHERE amt < ANY (SELECT amt FROM orders WHERE cnum IN (SELECT cnum FROM cust WHERE city = 'San Jose')); 


SELECT * FROM cust WHERE rating > ALL (SELECT rating FROM cust WHERE city = 'Paris'); 


SELECT * FROM cust WHERE rating >= ANY (SELECT rating FROM cust WHERE snum = (SELECT snum FROM salespeople WHERE sname = 'Serres')); 


SELECT * FROM salespeople s WHERE city != ALL (SELECT city FROM cust c WHERE c.snum = s.snum); 


SELECT * FROM orders WHERE amt > ALL (SELECT amt FROM orders WHERE cnum IN (SELECT cnum FROM cust WHERE city = 'London')); 


SELECT sname, city FROM salespeople WHERE city = 'London' UNION SELECT cname, city FROM cust WHERE city = 'London'; 


SELECT snum, odate, MAX(amt), MIN(amt) FROM orders GROUP BY snum, odate; 


SELECT sname, 'Matched' FROM salespeople s WHERE EXISTS (SELECT * FROM cust c WHERE c.city = s.city AND c.snum = s.snum) UNION SELECT sname, 'Not Matched' FROM salespeople s WHERE NOT EXISTS (SELECT * FROM cust c WHERE c.city = s.city AND c.snum = s.snum); 


SELECT cname, city, rating, 'High Rating' FROM cust WHERE rating >= 200 UNION SELECT cname, city, rating, 'Low Rating' FROM cust WHERE rating < 200; 


SELECT sname, snum FROM salespeople WHERE snum IN (SELECT snum FROM orders GROUP BY snum HAVING COUNT(*) > 1) UNION SELECT cname, cnum FROM cust WHERE cnum IN (SELECT cnum FROM orders GROUP BY cnum HAVING COUNT(*) > 1) ORDER BY 1; 


SELECT snum FROM salespeople WHERE city = 'San Jose' UNION SELECT cnum FROM cust WHERE city = 'San Jose' UNION ALL SELECT onum FROM orders WHERE odate = '03-OCT-94'; 


SELECT sname FROM salespeople WHERE city = 'London' AND snum IN (SELECT snum FROM cust WHERE city = 'London'); 


SELECT sname FROM salespeople WHERE city = 'London' AND snum NOT IN (SELECT snum FROM cust WHERE city = 'London'); 


SELECT sname, cname FROM salespeople LEFT JOIN cust ON salespeople.snum = cust.snum UNION SELECT sname, cname FROM salespeople RIGHT JOIN cust ON salespeople.snum = cust.snum;