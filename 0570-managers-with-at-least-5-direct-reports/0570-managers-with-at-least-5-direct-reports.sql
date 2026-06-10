# Write your MySQL query statement below

select m.name from Employee m join Employee r on m.id=r.managerId group by m.id having count(m.id)>=5 ;