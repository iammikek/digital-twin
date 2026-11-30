<!-- Source: PHP Documentation, php/doc-en, reference/ibm_db2/functions/db2-column-privileges.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

db2_column_privileges

Returns a result set listing the columns and associated privileges for a table

# Description

    resource db2_column_privileges(resource $connection, [string $qualifier = null], [string $schema = null], [string $table_name = null], [string $column_name = null])

Returns a result set listing the columns and associated privileges for a table.

# Parameters

`connection`  
A valid connection to an IBM DB2, Cloudscape, or Apache Derby database.

`qualifier`  
A qualifier for DB2 databases running on OS/390 or z/OS servers. For other databases, pass `null` or an empty string.

`schema`  
The schema which contains the tables. To match all schemas, pass `null` or an empty string.

`table_name`  
The name of the table or view. To match all tables in the database, pass `null` or an empty string.

`column_name`  
The name of the column. To match all columns in the table, pass `null` or an empty string.

# Return Values

Returns a statement resource with a result set containing rows describing the column privileges for columns matching the specified parameters. The rows are composed of the following columns:

| Column name | Description |
|----|----|
| TABLE_CAT | Name of the catalog. The value is NULL if this table does not have catalogs. |
| TABLE_SCHEM | Name of the schema. |
| TABLE_NAME | Name of the table or view. |
| COLUMN_NAME | Name of the column. |
| GRANTOR | Authorization ID of the user who granted the privilege. |
| GRANTEE | Authorization ID of the user to whom the privilege was granted. |
| PRIVILEGE | The privilege for the column. |
| IS_GRANTABLE | Whether the GRANTEE is permitted to grant this privilege to other users. |

# See Also

db2_columns

db2_foreign_keys

db2_primary_keys

db2_procedure_columns

db2_procedures

db2_special_columns

db2_statistics

db2_table_privileges

db2_tables
