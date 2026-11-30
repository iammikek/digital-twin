<!-- Source: PHP Documentation, php/doc-en, reference/wkhtmltox/wkhtmltox/image/converter/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

wkhtmltox\Image\Converter::\_\_construct

Create a new Image converter

# Description

public

wkhtmltox\Image\Converter::\_\_construct

string

buffer

array

settings

Creates an Image converter, optionally taking an input buffer and configuration settings

# Parameters

`buffer`  
HTML

`settings`  
<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Values</th>
<th>Changelog</th>
</tr>
</thead>
<tbody>
<tr>
<td>in</td>
<td>URL or path of the input file, if "-" stdin is used</td>
<td>/path/to/markup.html</td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>out</td>
<td>path of output file, if "-" stdout is used, by default an internal buffer is used</td>
<td>/path/to/output.png</td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>fmt</td>
<td>output format to use</td>
<td><table>
<tbody>
<tr>
<td>""</td>
<td>default</td>
</tr>
<tr>
<td>jpg</td>
<td>output as JPEG</td>
</tr>
<tr>
<td>png</td>
<td>output as PNG</td>
</tr>
<tr>
<td>bmp</td>
<td>output as bitmap</td>
</tr>
<tr>
<td>svg</td>
<td>output as SVG</td>
</tr>
</tbody>
</table></td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>transparent</td>
<td>when outputting a PNG or SVG, make the white background transparent</td>
<td>boolean</td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>screenWidth</td>
<td>the with of the screen used to render in pixels</td>
<td>800</td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>smartWidth</td>
<td>when true, screenWidth is expanded to the content width</td>
<td>boolean</td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>quality</td>
<td>compression factor to use when outputting a JPEG image</td>
<td>94</td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>crop.left</td>
<td>left/x coordinate of the window to capture in pixels</td>
<td>200</td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>crop.top</td>
<td>top/y coordinate of the window to capture in pixels</td>
<td>200</td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>crop.width</td>
<td>width of the window to capture in pixels</td>
<td>200</td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>crop.height</td>
<td>height of the window to capture in pixels</td>
<td>200</td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>load.cookieJar</td>
<td>path of file used to load and store cookies</td>
<td>/tmp/cookies.txt</td>
<td>&gt;= 0.1.0</td>
</tr>
</tbody>
</table>
