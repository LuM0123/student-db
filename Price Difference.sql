SELECT a.Service, a.Product, b.Product, a.Price, b.Price, a.Price - b.Price, a.Unit
FROM Cloud_pricing a
INNER JOIN Cloud_pricing b
ON a.Service = b.Service
WHERE a.Provider = 'Azure' AND b.Provider = 'Alibaba Cloud'