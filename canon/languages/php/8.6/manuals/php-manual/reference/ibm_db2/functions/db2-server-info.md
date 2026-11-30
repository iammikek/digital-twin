<!-- Source: PHP Documentation, php/doc-en, reference/ibm_db2/functions/db2-server-info.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

db2_server_info

Returns an object with properties that describe the DB2 database server

# Description

    stdClass db2_server_info(resource $connection)

This function returns an object with read-only properties that return information about the IBM DB2, Cloudscape, or Apache Derby database server. The following table lists the database server properties:

<table>
<caption>Database server properties</caption>
<thead>
<tr>
<th>Property name</th>
<th>Return type</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>DBMS_NAME</td>
<td>string</td>
<td>The name of the database server to which you are connected. For DB2 servers this is a combination of <code>DB2</code> followed by the operating system on which the database server is running.</td>
</tr>
<tr>
<td>DBMS_VER</td>
<td>string</td>
<td>The version of the database server, in the form of a string "MM.mm.uuuu" where <code>MM</code> is the major version, <code>mm</code> is the minor version, and <code>uuuu</code> is the update. For example, "08.02.0001" represents major version 8, minor version 2, update 1.</td>
</tr>
<tr>
<td>DB_CODEPAGE</td>
<td>int</td>
<td>The code page of the database to which you are connected.</td>
</tr>
<tr>
<td>DB_NAME</td>
<td>string</td>
<td>The name of the database to which you are connected.</td>
</tr>
<tr>
<td>DFT_ISOLATION</td>
<td>string</td>
<td><p>The default transaction isolation level supported by the server:</p>
<dl>
<dt>UR</dt>
<dd>
<p>Uncommitted read: changes are immediately visible by all concurrent transactions.</p>
</dd>
<dt>CS</dt>
<dd>
<p>Cursor stability: a row read by one transaction can be altered and committed by a second concurrent transaction.</p>
</dd>
<dt>RS</dt>
<dd>
<p>Read stability: a transaction can add or remove rows matching a search condition or a pending transaction.</p>
</dd>
<dt>RR</dt>
<dd>
<p>Repeatable read: data affected by pending transaction is not available to other transactions.</p>
</dd>
<dt>NC</dt>
<dd>
<p>No commit: any changes are visible at the end of a successful operation. Explicit commits and rollbacks are not allowed.</p>
</dd>
</dl></td>
</tr>
<tr>
<td>IDENTIFIER_QUOTE_CHAR</td>
<td>string</td>
<td>The character used to delimit an identifier.</td>
</tr>
<tr>
<td>INST_NAME</td>
<td>string</td>
<td>The instance on the database server that contains the database.</td>
</tr>
<tr>
<td>ISOLATION_OPTION</td>
<td>array</td>
<td>An array of the isolation options supported by the database server. The isolation options are described in the DFT_ISOLATION property.</td>
</tr>
<tr>
<td>KEYWORDS</td>
<td>array</td>
<td>An array of the keywords reserved by the database server.</td>
</tr>
<tr>
<td>LIKE_ESCAPE_CLAUSE</td>
<td>bool</td>
<td><code>true</code> if the database server supports the use of <code>%</code> and <code>_</code> wildcard characters. <code>false</code> if the database server does not support these wildcard characters.</td>
</tr>
<tr>
<td>MAX_COL_NAME_LEN</td>
<td>int</td>
<td>Maximum length of a column name supported by the database server, expressed in bytes.</td>
</tr>
<tr>
<td>MAX_IDENTIFIER_LEN</td>
<td>int</td>
<td>Maximum length of an SQL identifier supported by the database server, expressed in characters.</td>
</tr>
<tr>
<td>MAX_INDEX_SIZE</td>
<td>int</td>
<td>Maximum size of columns combined in an index supported by the database server, expressed in bytes.</td>
</tr>
<tr>
<td>MAX_PROC_NAME_LEN</td>
<td>int</td>
<td>Maximum length of a procedure name supported by the database server, expressed in bytes.</td>
</tr>
<tr>
<td>MAX_ROW_SIZE</td>
<td>int</td>
<td>Maximum length of a row in a base table supported by the database server, expressed in bytes.</td>
</tr>
<tr>
<td>MAX_SCHEMA_NAME_LEN</td>
<td>int</td>
<td>Maximum length of a schema name supported by the database server, expressed in bytes.</td>
</tr>
<tr>
<td>MAX_STATEMENT_LEN</td>
<td>int</td>
<td>Maximum length of an SQL statement supported by the database server, expressed in bytes.</td>
</tr>
<tr>
<td>MAX_TABLE_NAME_LEN</td>
<td>int</td>
<td>Maximum length of a table name supported by the database server, expressed in bytes.</td>
</tr>
<tr>
<td>NON_NULLABLE_COLUMNS</td>
<td>bool</td>
<td><code>true</code> if the database server supports columns that can be defined as NOT NULL, <code>false</code> if the database server does not support columns defined as NOT NULL.</td>
</tr>
<tr>
<td>PROCEDURES</td>
<td>bool</td>
<td><code>true</code> if the database server supports the use of the CALL statement to call stored procedures, <code>false</code> if the database server does not support the CALL statement.</td>
</tr>
<tr>
<td>SPECIAL_CHARS</td>
<td>string</td>
<td>A string containing all of the characters other than a-Z, 0-9, and underscore that can be used in an identifier name.</td>
</tr>
<tr>
<td>SQL_CONFORMANCE</td>
<td>string</td>
<td><p>The level of conformance to the ANSI/ISO SQL-92 specification offered by the database server:</p>
<dl>
<dt>ENTRY</dt>
<dd>
<p>Entry-level SQL-92 compliance.</p>
</dd>
<dt>FIPS127</dt>
<dd>
<p>FIPS-127-2 transitional compliance.</p>
</dd>
<dt>FULL</dt>
<dd>
<p>Full level SQL-92 compliance.</p>
</dd>
<dt>INTERMEDIATE</dt>
<dd>
<p>Intermediate level SQL-92 compliance.</p>
</dd>
</dl></td>
</tr>
</tbody>
</table>

# Parameters

`connection`  
Specifies an active DB2 client connection.

# Return Values

Returns an object on a successful call,

# Examples

<div class="example">

<div class="title">

A `db2_server_info` example

</div>

To retrieve information about the server, you must pass a valid database connection resource to `db2_server_info`.

```
<?php

$conn = db2_connect('sample', 'db2inst1', 'ibmdb2');

$server = db2_server_info( $conn );

if ($server) {
    echo "DBMS_NAME: ";                 var_dump( $server->DBMS_NAME );
    echo "DBMS_VER: ";                  var_dump( $server->DBMS_VER );
    echo "DB_CODEPAGE: ";               var_dump( $server->DB_CODEPAGE );
    echo "DB_NAME: ";                   var_dump( $server->DB_NAME );
    echo "INST_NAME: ";                 var_dump( $server->INST_NAME );
    echo "SPECIAL_CHARS: ";             var_dump( $server->SPECIAL_CHARS );
    echo "KEYWORDS: ";                  var_dump( sizeof($server->KEYWORDS) );
    echo "DFT_ISOLATION: ";             var_dump( $server->DFT_ISOLATION );
    echo "ISOLATION_OPTION: ";
    $il = '';
    foreach( $server->ISOLATION_OPTION as $opt )
    {
       $il .= $opt." ";
    }
    var_dump( $il );
    echo "SQL_CONFORMANCE: ";           var_dump( $server->SQL_CONFORMANCE );
    echo "PROCEDURES: ";                var_dump( $server->PROCEDURES );
    echo "IDENTIFIER_QUOTE_CHAR: ";     var_dump( $server->IDENTIFIER_QUOTE_CHAR );
    echo "LIKE_ESCAPE_CLAUSE: ";        var_dump( $server->LIKE_ESCAPE_CLAUSE );
    echo "MAX_COL_NAME_LEN: ";          var_dump( $server->MAX_COL_NAME_LEN );
    echo "MAX_ROW_SIZE: ";              var_dump( $server->MAX_ROW_SIZE );
    echo "MAX_IDENTIFIER_LEN: ";        var_dump( $server->MAX_IDENTIFIER_LEN );
    echo "MAX_INDEX_SIZE: ";            var_dump( $server->MAX_INDEX_SIZE );
    echo "MAX_PROC_NAME_LEN: ";         var_dump( $server->MAX_PROC_NAME_LEN );
    echo "MAX_SCHEMA_NAME_LEN: ";       var_dump( $server->MAX_SCHEMA_NAME_LEN );
    echo "MAX_STATEMENT_LEN: ";         var_dump( $server->MAX_STATEMENT_LEN );
    echo "MAX_TABLE_NAME_LEN: ";        var_dump( $server->MAX_TABLE_NAME_LEN );
    echo "NON_NULLABLE_COLUMNS: ";      var_dump( $server->NON_NULLABLE_COLUMNS );

    db2_close($conn);
}
?>
```

    DBMS_NAME: string(9) "DB2/LINUX"
    DBMS_VER: string(10) "08.02.0000"
    DB_CODEPAGE: int(1208)
    DB_NAME: string(6) "SAMPLE"
    INST_NAME: string(8) "db2inst1"
    SPECIAL_CHARS: string(2) "@#"
    KEYWORDS: int(179)
    DFT_ISOLATION: string(2) "CS"
    ISOLATION_OPTION: string(12) "UR CS RS RR "
    SQL_CONFORMANCE: string(7) "FIPS127"
    PROCEDURES: bool(true)
    IDENTIFIER_QUOTE_CHAR: string(1) """
    LIKE_ESCAPE_CLAUSE: bool(true)
    MAX_COL_NAME_LEN: int(30)
    MAX_ROW_SIZE: int(32677)
    MAX_IDENTIFIER_LEN: int(18)
    MAX_INDEX_SIZE: int(1024)
    MAX_PROC_NAME_LEN: int(128)
    MAX_SCHEMA_NAME_LEN: int(30)
    MAX_STATEMENT_LEN: int(2097152)
    MAX_TABLE_NAME_LEN: int(128)
    NON_NULLABLE_COLUMNS: bool(true)

</div>

# See Also

db2_client_info
