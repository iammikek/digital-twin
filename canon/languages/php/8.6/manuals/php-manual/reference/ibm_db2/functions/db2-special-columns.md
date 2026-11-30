<!-- Source: PHP Documentation, php/doc-en, reference/ibm_db2/functions/db2-special-columns.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

db2_special_columns

Returns a result set listing the unique row identifier columns for a table

# Description

    resource db2_special_columns(resource $connection, string $qualifier, string $schema, string $table_name, int $scope)

Returns a result set listing the unique row identifier columns for a table.

# Parameters

`connection`  
A valid connection to an IBM DB2, Cloudscape, or Apache Derby database.

`qualifier`  
A qualifier for DB2 databases running on OS/390 or z/OS servers. For other databases, pass `null` or an empty string.

`schema`  
The schema which contains the tables.

`table_name`  
The name of the table.

`scope`  
Integer value representing the minimum duration for which the unique row identifier is valid. This can be one of the following values:

| Integer value | SQL constant | Description |
|----|----|----|
| 0 | SQL_SCOPE_CURROW | Row identifier is valid only while the cursor is positioned on the row. |
| 1 | SQL_SCOPE_TRANSACTION | Row identifier is valid for the duration of the transaction. |
| 2 | SQL_SCOPE_SESSION | Row identifier is valid for the duration of the connection. |

# Return Values

Returns a statement resource with a result set containing rows with unique row identifier information for a table. The rows are composed of the following columns:

<table>
<thead>
<tr>
<th>Column name</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>SCOPE</td>
<td><table>
<thead>
<tr>
<th>Integer value</th>
<th>SQL constant</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>0</td>
<td>SQL_SCOPE_CURROW</td>
<td>Row identifier is valid only while the cursor is positioned on the row.</td>
</tr>
<tr>
<td>1</td>
<td>SQL_SCOPE_TRANSACTION</td>
<td>Row identifier is valid for the duration of the transaction.</td>
</tr>
<tr>
<td>2</td>
<td>SQL_SCOPE_SESSION</td>
<td>Row identifier is valid for the duration of the connection.</td>
</tr>
</tbody>
</table></td>
</tr>
<tr>
<td>COLUMN_NAME</td>
<td>Name of the unique column.</td>
</tr>
<tr>
<td>DATA_TYPE</td>
<td>SQL data type for the column.</td>
</tr>
<tr>
<td>TYPE_NAME</td>
<td>Character string representation of the SQL data type for the column.</td>
</tr>
<tr>
<td>COLUMN_SIZE</td>
<td>An integer value representing the size of the column.</td>
</tr>
<tr>
<td>BUFFER_LENGTH</td>
<td>Maximum number of bytes necessary to store data from this column.</td>
</tr>
<tr>
<td>DECIMAL_DIGITS</td>
<td>The scale of the column, or <code>null</code> where scale is not applicable.</td>
</tr>
<tr>
<td>NUM_PREC_RADIX</td>
<td>An integer value of either <code>10</code> (representing an exact numeric data type), <code>2</code> (representing an approximate numeric data type), or <code>null</code> (representing a data type for which radix is not applicable).</td>
</tr>
<tr>
<td>PSEUDO_COLUMN</td>
<td>Always returns 1.</td>
</tr>
</tbody>
</table>

# See Also

db2_column_privileges

db2_columns

db2_foreign_keys

db2_primary_keys

db2_procedure_columns

db2_procedures

db2_statistics

db2_table_privileges

db2_tables
