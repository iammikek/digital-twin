<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-gettypeinfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_gettypeinfo

Retrieves information about data types supported by the data source

# Description

    Odbc\Result odbc_gettypeinfo(Odbc\Connection $odbc, [int $data_type = 0])

Retrieves information about data types supported by the data source.

# Parameters

`odbc`  

`data_type`  
The data type, which can be used to restrict the information to a single data type.

# Return Values

The result set has the following columns:

- TYPE_NAME

- DATA_TYPE

- PRECISION

- LITERAL_PREFIX

- LITERAL_SUFFIX

- CREATE_PARAMS

- NULLABLE

- CASE_SENSITIVE

- SEARCHABLE

- UNSIGNED_ATTRIBUTE

- MONEY

- AUTO_INCREMENT

- LOCAL_TYPE_NAME

- MINIMUM_SCALE

- MAXIMUM_SCALE

The result set is ordered by DATA_TYPE and TYPE_NAME.

# Changelog

| Version | Description |
|---------|-------------|
