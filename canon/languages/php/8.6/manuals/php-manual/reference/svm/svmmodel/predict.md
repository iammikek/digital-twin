<!-- Source: PHP Documentation, php/doc-en, reference/svm/svmmodel/predict.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SVMModel::predict

Predict a value for previously unseen data

# Description

    float SVMModel::predict(array $data)

This function accepts an array of data and attempts to predict the class or regression value based on the model extracted from previously trained data.

# Parameters

`data`  
The array to be classified. This should be a series of key =\> value pairs in increasing key order, but not necessarily continuous.

# Return Values

Float the predicted value. This will be a class label in the case of classification, a real value in the case of regression. Throws SVMException on error

# See Also

SVM::train
