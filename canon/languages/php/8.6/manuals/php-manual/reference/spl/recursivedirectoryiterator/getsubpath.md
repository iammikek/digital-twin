<!-- Source: PHP Documentation, php/doc-en, reference/spl/recursivedirectoryiterator/getsubpath.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RecursiveDirectoryIterator::getSubPath

Get sub path

# Description

    string RecursiveDirectoryIterator::getSubPath()

Returns the sub path relative to the directory given in the constructor.

# Parameters

# Return Values

The sub path.

# Examples

<div id="recursivedirectoryiterator.getsubpath.example.basic" class="example">

<div class="title">

`getSubPath` example

</div>

```
    
      $directory = '/tmp';
      
      $it = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($directory));
      
      foreach ($it as $file) {
          echo 'SubPathName: ' . $it->getSubPathName() . "\n";
          echo 'SubPath:     ' . $it->getSubPath() . "\n\n";
      }
    
    
```

        
         SubPathName: fruit/apple.xml
         SubPath:     fruit
         
         SubPathName: stuff.xml
         SubPath:     
         
         SubPathName: veggies/carrot.xml
         SubPath:     veggies
        
        

</div>

# See Also

RecursiveDirectoryIterator::getSubPathName, RecursiveDirectoryIterator::key
