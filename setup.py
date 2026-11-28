from setuptools import find_packages, setup 
#setuptools is a packages which provide tools packaging python project
#find package is a function used to find packages inside our function
from typing import List #list used to make list for the output when required

HYPEN_E_DOT = '-e.'

def get_requirements(file_path:str)->List[str]:
    requirements=[]
    with open(file_path) as file_obj:
        requirements=file_obj.readlines()
        requirements=[req.replace("\n","") for req in requirements]
    
    if HYPEN_E_DOT in requirements:
        requirements.remove(HYPEN_E_DOT)
    return requirements
#created to install requirment by setup file (takes path of requirments.txt and install it)

setup(
    name='fault detection',
    version='0.0.1',
    author='Nachiket',
    author_email='nachiketmr.360@gmail.com',
    install_requirements=get_requirements('requirements.txt'), #we cal also write direct names but it's better to give file
    packages=find_packages() #find the packages used in project
) #contains meta data about the project


