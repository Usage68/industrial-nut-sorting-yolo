import numpy as np
import cv2

class PolygonPower:
    def is_clockwise(self, contour):
        """
        contour: np.ndarray shape (N,2) hoặc list [[x,y],...]
        """
        contour = np.asarray(contour)
        n = len(contour)
        s = 0
        for i in range(n):
            p1 = contour[i]
            p2 = contour[(i+1)%n]
            s += (p2[0] - p1[0]) * (p2[1] + p1[1])
        return s < 0
    
    def get_merge_point_idx(self, cnt1, cnt2):
        """
        cnt1, cnt2: np.ndarray shape (N,2)
        """
        cnt1 = np.asarray(cnt1).reshape(-1,2)
        cnt2 = np.asarray(cnt2).reshape(-1,2)
        idx1, idx2 = 0, 0
        min_dist = float('inf')
        for i, p1 in enumerate(cnt1):
            for j, p2 in enumerate(cnt2):
                dist = (p1[0]-p2[0])**2 + (p1[1]-p2[1])**2
                if dist < min_dist:
                    min_dist = dist
                    idx1, idx2 = i, j
        return idx1, idx2     

    def merge_contour(self, cnt1, cnt2, idx1, idx2):
        """
        cnt1, cnt2: np.ndarray shape (N,2)
        """
        return np.concatenate([
            cnt1[:idx1+1],
            cnt2[idx2:],
            cnt2[:idx2+1],
            cnt1[idx1:]
        ])

    def merge_parent_child(self, parent, child):
        """
        parent, child: np.ndarray shape (N,2) hoặc list [[x,y],...]
        """
        parent = np.asarray(parent).reshape(-1,2)
        child = np.asarray(child).reshape(-1,2)
        if not self.is_clockwise(parent):
            parent = parent[::-1]
        if self.is_clockwise(child):
            child = child[::-1]
        idx1, idx2 = self.get_merge_point_idx(parent, child)
        merged = self.merge_contour(parent, child, idx1, idx2)
        return merged

    def is_inside(self, polygon_parent, polygon_child):
        """
        polygon_parent, polygon_child: np.ndarray shape (N,2) hoặc list [[x,y],...]
        """
        parent = np.asarray(polygon_parent, dtype=np.float32).reshape(-1,2)
        child = np.asarray(polygon_child, dtype=np.float32).reshape(-1,2)
        
        # đảm bảo parent có hướng ngược chiều kim đồng hồ
        if self.is_clockwise(parent):
            parent = parent[::-1]

        for p in child:
            res = cv2.pointPolygonTest(parent, (p[0], p[1]), False)
            if res < 0:
                return False
        return True
