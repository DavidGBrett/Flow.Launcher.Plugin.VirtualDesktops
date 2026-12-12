# -*- coding: utf-8 -*-

import sys,os
from typing import Optional

parent_folder_path = os.path.abspath(os.path.dirname(__file__))
sys.path.append(parent_folder_path)
sys.path.append(os.path.join(parent_folder_path, 'lib'))
sys.path.append(os.path.join(parent_folder_path, 'plugin'))

from flowlauncher import FlowLauncher

from pyvda import VirtualDesktop, get_virtual_desktops

class VirtualDesktops(FlowLauncher):

    def query(self,  param: str = ''):

        results = []

        virtual_desktops = get_virtual_desktops()

        current_vd = VirtualDesktop(current=True)

        filter = param.strip().lower()
        
        for vd in virtual_desktops:
            name = self.get_desktop_name(vd)

            if filter not in name.lower():
                continue

            score = 0
            subtitle = ""

            if vd.id == current_vd.id:
                # If this is the current vd, make sure its last using a low score
                score = -100

                subtitle = "Current Desktop"
        

            results.append({
                "Title": name,
                "SubTitle": subtitle,
                "Score": score,
                "IcoPath": "assets/main_icon.png",
                "JsonRPCAction": {
                    "method": "switch_to_desktop",
                    "parameters": [str(vd.id)]
                }
            })

        return results
    
    def get_desktop_name(self, vd:VirtualDesktop):
        name = ""
        try:
            name = vd.name
        except  NotImplementedError as e: pass

        if name == "":
            name = f"Desktop {vd.number}"
        
        return name

    def find_desktop(self, desktop_id: str) -> Optional[VirtualDesktop]:
        for vd in get_virtual_desktops():
            if str(vd.id) == desktop_id:
                return vd

        return None

    def switch_to_desktop(self, desktop_id: str):

        desktop = self.find_desktop(desktop_id)

        # the desktop can be closed between building the results and picking one
        if desktop is None:
            return

        desktop.go()

if __name__ == "__main__":
    VirtualDesktops()
