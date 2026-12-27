#!/usr/bin/env python3


import argparse
from pathlib import Path
import stat
from sys import exit

class InitAgrs:

    def __init__(self):

        self.parser = argparse.ArgumentParser()

    def __call__(self):

        self.parser.add_argument('-p','--path',dest='path_user',help='Specify a file or directory path')
        self.parser.add_argument('-f','--file-parent',dest='file_parent_user',action='store_true',help='Resolve to the parent directory (accepts files or directories)')

        self.group = self.parser.add_mutually_exclusive_group()
        self.group.add_argument('-s','--stem',dest='stem_user',action='store_true',help='Show only the stem (without extension')
        self.group.add_argument('-e','--extension',dest='extension_user',action='store_true',help='Show only the extension')
        self.group.add_argument('-d','--data',dest='data_user',action='store_true',help='Display detailed file statistics and metadata')

        self.parser.args = self.parser.parse_args()
        return self.parser.args




class LsPy:

    def __init__(self,*,path: str,arg_stem: bool,arg_ext: bool,arg_data: bool,is_parent_file: bool):
        try:
            if is_parent_file:
                self.PATH = Path(path).parent
            else:
                self.PATH = Path(path)
        except TypeError:
            print('For help via -h/--help')
            exit()

        self.arg_stem = arg_stem
        self.arg_ext = arg_ext
        self.arg_data = arg_data
 

    def __call__(self):
        try:
            if self.arg_ext:

                for path in self.PATH.iterdir():
                    if path.is_dir():
                        print(f'\033[34m{path}\033[0m',end=' ')
                    else:
                        print(path.suffix,end=' ')
                print('\n')

            elif self.arg_stem:

                for path in self.PATH.iterdir():
                    if path.is_dir():
                        print(f'\033[34m{path}\033[0m',end=' ')
                    else:
                        print(path.stem,end=' ')
                print('\n')

            elif self.arg_data:

                for path in self.PATH.iterdir():
                    if path.is_dir():
                        print(f'\033[34m{path}\033[0m Size:\t{path.stat().st_size} Mode:\t{stat.filemode(path.stat().st_mode)} Uid:\t{path.stat().st_uid} Gid:\t{path.stat().st_gid}',end='\n')
                    else:
                        print(path,f'Size:\t{path.stat().st_size} Mode:\t{stat.filemode(path.stat().st_mode)} Uid:\t{path.stat().st_uid} Gid:\t{path.stat().st_gid}',end='\n')
                print('\n')

            else:

                for path in self.PATH.iterdir():
                    if path.is_dir():
                        print(f'\033[34m{path}\033[0m',end=' ')
                    else:
                        print(path,end=' ')
                print('\n')
        except FileNotFoundError:
            print('Path no found')   

if __name__ == '__main__':

    init_arg = InitAgrs()
    args = init_arg()

    ls_py = LsPy(path=args.path_user,arg_stem=  args.stem_user, arg_ext= args.extension_user,is_parent_file=args.file_parent_user,arg_data=args.data_user)
    ls_py()