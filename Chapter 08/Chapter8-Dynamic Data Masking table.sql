-- Enable Dynamic Data Masking by creating a table with masked columns-
-
CREATE TABLE dbo.Customers (
    CustomerID INT IDENTITY(1,1) PRIMARY KEY,
    Email VARCHAR(100) MASKED WITH (FUNCTION = 'email()'),
    SSN CHAR(11) MASKED WITH (FUNCTION = 'partial(0,"XXX-XX-",4)')
);
