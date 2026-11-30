<!-- Source: PHP Documentation, php/doc-en, reference/ibm_db2/functions/db2-procedure-columns.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

db2_procedure_columns

Returns a result set listing stored procedure parameters

# Description

    resource db2_procedure_columns(resource $connection, string $qualifier, string $schema, string $procedure, string $parameter)

Returns a result set listing the parameters for one or more stored procedures.

# Parameters

`connection`  
A valid connection to an IBM DB2, Cloudscape, or Apache Derby database.

`qualifier`  
A qualifier for DB2 databases running on OS/390 or z/OS servers. For other databases, pass `null` or an empty string.

`schema`  
The schema which contains the procedures. This parameter accepts a search pattern containing `_` and `%` as wildcards.

`procedure`  
The name of the procedure. This parameter accepts a search pattern containing `_` and `%` as wildcards.

`parameter`  
The name of the parameter. This parameter accepts a search pattern containing `_` and `%` as wildcards. If this parameter is `null`, all parameters for the specified stored procedures are returned.

# Return Values

Returns a statement resource with a result set containing rows describing the parameters for the stored procedures matching the specified parameters. The rows are composed of the following columns:

<table>
<thead>
<tr>
<th>Column name</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>PROCEDURE_CAT</td>
<td>The catalog that contains the procedure. The value is <code>null</code> if this table does not have catalogs.</td>
</tr>
<tr>
<td>PROCEDURE_SCHEM</td>
<td>Name of the schema that contains the stored procedure.</td>
</tr>
<tr>
<td>PROCEDURE_NAME</td>
<td>Name of the procedure.</td>
</tr>
<tr>
<td>COLUMN_NAME</td>
<td>Name of the parameter.</td>
</tr>
<tr>
<td>COLUMN_TYPE</td>
<td><p>An integer value representing the type of the parameter:</p>
<table>
<thead>
<tr>
<th>Return value</th>
<th>Parameter type</th>
</tr>
</thead>
<tbody>
<tr>
<td>1 (SQL_PARAM_INPUT)</td>
<td>Input (IN) parameter.</td>
</tr>
<tr>
<td>2 (SQL_PARAM_INPUT_OUTPUT)</td>
<td>Input/output (INOUT) parameter.</td>
</tr>
<tr>
<td>3 (SQL_PARAM_OUTPUT)</td>
<td>Output (OUT) parameter.</td>
</tr>
</tbody>
</table></td>
</tr>
<tr>
<td>DATA_TYPE</td>
<td>The SQL data type for the parameter represented as an integer value.</td>
</tr>
<tr>
<td>TYPE_NAME</td>
<td>A string representing the data type for the parameter.</td>
</tr>
<tr>
<td>COLUMN_SIZE</td>
<td>An integer value representing the size of the parameter.</td>
</tr>
<tr>
<td>BUFFER_LENGTH</td>
<td>Maximum number of bytes necessary to store data for this parameter.</td>
</tr>
<tr>
<td>DECIMAL_DIGITS</td>
<td>The scale of the parameter, or <code>null</code> where scale is not applicable.</td>
</tr>
<tr>
<td>NUM_PREC_RADIX</td>
<td>An integer value of either <code>10</code> (representing an exact numeric data type), <code>2</code> (representing an approximate numeric data type), or <code>null</code> (representing a data type for which radix is not applicable).</td>
</tr>
<tr>
<td>NULLABLE</td>
<td>An integer value representing whether the parameter is nullable or not.</td>
</tr>
<tr>
<td>REMARKS</td>
<td>Description of the parameter.</td>
</tr>
<tr>
<td>COLUMN_DEF</td>
<td>Default value for the parameter.</td>
</tr>
<tr>
<td>SQL_DATA_TYPE</td>
<td>An integer value representing the size of the parameter.</td>
</tr>
<tr>
<td>SQL_DATETIME_SUB</td>
<td>Returns an integer value representing a datetime subtype code, or <code>null</code> for SQL data types to which this does not apply.</td>
</tr>
<tr>
<td>CHAR_OCTET_LENGTH</td>
<td>Maximum length in octets for a character data type parameter, which matches COLUMN_SIZE for single-byte character set data, or <code>null</code> for non-character data types.</td>
</tr>
<tr>
<td>ORDINAL_POSITION</td>
<td>The 1-indexed position of the parameter in the CALL statement.</td>
</tr>
<tr>
<td>IS_NULLABLE</td>
<td>A string value where 'YES' means that the parameter accepts or returns <code>null</code> values and 'NO' means that the parameter does not accept or return <code>null</code> values.</td>
</tr>
</tbody>
</table>

# See Also

db2_column_privileges

db2_columns

db2_foreign_keys

db2_primary_keys

db2_procedures

db2_special_columns

db2_statistics

db2_table_privileges

db2_tables
